#!/usr/bin/env python3
"""
hermes_skills installer — install any skill from this repo onto this machine.

    # from a clone
    python3 install.py dev-pair

    # or straight from GitHub, no clone needed
    curl -fsSL https://raw.githubusercontent.com/justinjohnson25600/hermes_skills/main/install.py \\
      | python3 - dev-pair

    python3 install.py --list             # what's available
    python3 install.py dev-pair --dry-run # show every action, change nothing

Piping a remote script into an interpreter means trusting the source. Read it
first if that matters to you — it is short on purpose.

What it does:
  1. Finds THIS machine's Hermes home (explicit HERMES_HOME or the
     platform default). An explicit missing home is refused, never redirected.
  2. Installs SKILL.md into <home>/skills/<category>/<name>/.
  3. If the skill ships code (declared in skill.json), installs it and writes a
     CLI shim onto PATH — a .cmd on Windows, a shebang script on POSIX.
  4. Runs the skill's own verify command and reports the result honestly.

Idempotent: re-running upgrades in place. Python 3.8+, stdlib only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

RAW_BASE = "https://raw.githubusercontent.com/justinjohnson25600/hermes_skills/main"
IS_WIN = os.name == "nt"


def log(msg: str) -> None:
    print(f"[install] {msg}")


# --------------------------------------------------------------------------
def resolve_hermes_home(use_env: bool = True) -> Path:
    """Same resolution order the installed tools use — keep these in step.

    use_env=False gives the DEFAULT home (what a plain install with no
    HERMES_HOME would use); the shared CLI shim belongs to that home.
    """
    env = os.environ.get("HERMES_HOME", "").strip() if use_env else ""
    if env:
        return Path(os.path.expanduser(os.path.expandvars(env)))

    suffix = os.environ.get("HERMES_DATA_DIR_SUFFIX", "")
    if IS_WIN:
        local = os.environ.get("LOCALAPPDATA", "").strip()
        base = Path(local) if local else Path.home() / "AppData" / "Local"
        return base / ("hermes" + suffix)
    return Path.home() / (".hermes" + suffix)


def bin_dir() -> Path:
    """Where a user-level CLI belongs on this platform."""
    if IS_WIN:
        local = os.environ.get("LOCALAPPDATA") or str(Path.home())
        return Path(local) / "hermes" / "bin"
    return Path.home() / ".local" / "bin"


def fetch(relpath: str, quiet: bool = False) -> str | None:
    """Read a repo file — from the local clone if we're in one, else GitHub."""
    local = Path(__file__).resolve().parent / relpath
    if local.is_file():
        return local.read_text(encoding="utf-8")
    url = f"{RAW_BASE}/{relpath}"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:  # noqa: S310
            return r.read().decode("utf-8")
    except Exception as e:
        # quiet=True for optional files (a missing index is not an error the
        # user needs to see while installing a skill by name).
        if not quiet:
            log(f"could not fetch {relpath}: {e}")
        return None


def list_skills() -> list[str]:
    here = Path(__file__).resolve().parent
    local = sorted(p.name for p in here.iterdir()
                   if p.is_dir() and (p / "SKILL.md").is_file())
    if local:
        return local
    idx = fetch("skills.json", quiet=True)
    if idx:
        try:
            return list(json.loads(idx))
        except Exception:
            pass
    return ["dev-pair"]


# --------------------------------------------------------------------------
def _shim_target(dest: Path) -> str | None:
    """The TARGET an existing shim points at, or None when unreadable."""
    try:
        text = dest.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    for line in text.splitlines():
        s = line.strip()
        for prefix in ('set "TARGET=', 'TARGET="'):
            if s.startswith(prefix):
                return s[len(prefix):].rstrip('"')
    return None


def write_shim(name: str, target: Path, py: str, dry: bool, home: Path | None = None) -> Path:
    """Create a CLI entry point that survives interpreter breakage.

    The shim is shared by every Hermes home on this account, so an install into
    a non-default home (a profile, a test's temporary home) must not repoint a
    working shim at itself: when that home is deleted, the CLI dies. Such an
    install keeps a working shim, repairs a dead one, and the shim itself falls
    back to the default home's copy whenever its own target has gone.
    """
    dest_dir = bin_dir()
    dest = dest_dir / (f"{name}.cmd" if IS_WIN else name)
    home = home or resolve_hermes_home()
    default_home = resolve_hermes_home(use_env=False)
    try:
        foreign = home.resolve() != default_home.resolve()
    except OSError:
        foreign = str(home) != str(default_home)
    fallback = None
    try:
        fallback = default_home / target.relative_to(home)
    except ValueError:
        pass
    if fallback is not None and str(fallback) == str(target):
        fallback = None
    if foreign and dest.exists():
        current = _shim_target(dest)
        if current and Path(current).is_file() and current != str(target):
            log(f"kept the existing {name} launcher ({dest} -> {current}): this install went to "
                f"{home}, not the default Hermes home {default_home}. Run {target} directly, or "
                "reinstall without HERMES_HOME to repoint the launcher.")
            return dest
    if IS_WIN:
        # A Hermes update can replace the environment that `py` lives in, which
        # left every devpair.cmd pointing at a deleted python.exe. Fall back the
        # way the POSIX shim does: the git-install venv, then whichever managed
        # environment this home has now, then the py launcher.
        body = "\r\n".join([
            "@echo off",
            f"rem {name} - installed by hermes_skills/install.py",
            "setlocal EnableExtensions",
            f'set "TARGET={target}"',
        ] + ([f'if not exist "%TARGET%" set "TARGET={fallback}"'] if fallback else []) + [
            f'set "PY={py}"',
            'if exist "%PY%" goto run',
            f'set "PY={home}\\hermes-agent\\venv\\Scripts\\python.exe"',
            'if exist "%PY%" goto run',
            f'for /d %%E in ("{home}\\installs\\*") do for /d %%V in ("%%E\\environments\\*") do '
            'if exist "%%V\\venv\\Scripts\\python.exe" set "PY=%%V\\venv\\Scripts\\python.exe"',
            'if exist "%PY%" goto run',
            "where py >nul 2>&1 && goto runpy",
            f"echo {name}: no working python found 1>&2",
            "exit /b 127",
            ":runpy",
            'py -3 "%TARGET%" %*',
            "exit /b %ERRORLEVEL%",
            ":run",
            '"%PY%" "%TARGET%" %*',
            "exit /b %ERRORLEVEL%",
            "",
        ])
    else:
        body = (
            "#!/bin/bash\n"
            f"# {name} — installed by hermes_skills/install.py\n"
            "set -u\n"
            f'TARGET="{target}"\n'
            + (f'[ -f "$TARGET" ] || TARGET="{fallback}"\n' if fallback else "")
            + f'for py in "{py}" python3.11 python3; do\n'
            '  if command -v "$py" >/dev/null 2>&1 && "$py" -c "import encodings" 2>/dev/null; then\n'
            '    exec "$py" "$TARGET" "$@"\n'
            "  fi\n"
            "done\n"
            f'echo "{name}: no working python found" >&2\n'
            "exit 127\n"
        )
    if dry:
        log(f"DRY-RUN would write shim {dest}")
        return dest
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest.write_text(body, encoding="utf-8")
    if not IS_WIN:
        dest.chmod(0o755)
    log(f"CLI installed: {dest}")
    if str(dest_dir) not in os.environ.get("PATH", ""):
        log(f"NOTE: {dest_dir} is not on PATH — add it to use `{name}` directly.")
    return dest


def _families_from_config(home: Path) -> dict[str, dict]:
    """Derive real reviewer entries from this machine's config.yaml.

    Two shapes matter and both appear in the wild:
      providers:            <- a map of configured provider IDs
        anthropic: {...}
      fallback_providers:   <- a list of provider/model pairs already proven
        - provider: zai-indirect
          model: glm-5.3
    The fallback list is the better source when present: those pairs are known
    to work on this box, so we prefer them over guessed model names.
    """
    known_family = [
        ("claude", ("anthropic", "claude")),
        ("kimi", ("kimi-coding", "kimi", "moonshot")),
        ("glm", ("zai-indirect", "zai", "zhipu", "glm")),
        ("gpt", ("openai-codex", "openai", "azure")),
        ("qwen", ("qwen", "dashscope", "unsloth", "lmstudio")),
        ("gemini", ("gemini", "google", "vertex")),
    ]
    default_model = {"claude": "claude-sonnet-4.6", "kimi": "kimi-k3",
                     "glm": "glm-5.3", "gpt": "gpt-5.6-luna",
                     "qwen": "qwen3.8-9b", "gemini": "gemini-2.5-pro"}

    def family_of(provider: str) -> str | None:
        p = (provider or "").lower()
        for fam, names in known_family:
            if any(n in p for n in names):
                return fam
        return None

    roster: dict[str, dict] = {}
    yml = home / "config.yaml"
    if not yml.is_file():
        return roster
    try:
        lines = yml.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return roster

    # Pass 1 — fallback_providers / model: real provider+model pairs.
    pending_provider = None
    in_list = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        if line and not line[0].isspace():
            in_list = stripped.startswith(("fallback_providers:", "model:"))
            pending_provider = None
            continue
        if not in_list:
            continue
        if "provider:" in stripped:
            pending_provider = stripped.split("provider:", 1)[1].strip().strip("\"'")
        elif "model:" in stripped and pending_provider:
            model = stripped.split("model:", 1)[1].strip().strip("\"'")
            fam = family_of(pending_provider)
            if fam and fam not in roster and model:
                roster[fam] = {"model": model, "provider": pending_provider,
                               "family": fam, "label": f"{pending_provider}/{model}"}
            pending_provider = None

    # Pass 2 — a providers: map, for families the fallback list didn't cover.
    in_providers = False
    for line in lines:
        if line.startswith("#"):
            continue
        if line.startswith("providers:"):
            in_providers = True
            continue
        if in_providers:
            if line and not line[0].isspace():
                break
            if line.startswith("  ") and not line.startswith("    ") \
                    and line.strip().endswith(":"):
                prov = line.strip().rstrip(":")
                fam = family_of(prov)
                if fam and fam not in roster:
                    roster[fam] = {"model": default_model.get(fam, "unknown"),
                                   "provider": prov, "family": fam,
                                   "label": f"{prov}/{default_model.get(fam, '')}"}
    return roster


def build_reviewer_config(home: Path, state_dir: Path, dry: bool) -> None:
    """Seed dev-pair's roster from THIS machine's configured providers.

    A roster copied from another box names providers that may not exist here,
    so the reviewers are derived from the local config.yaml where possible.
    """
    cfg_file = state_dir / "config.json"
    if cfg_file.is_file():
        log("roster: config.json already present, leaving it alone")
        return

    roster = _families_from_config(home)

    if len(roster) < 2:
        log("roster: fewer than 2 provider families detected — writing a TEMPLATE.")
        log("        Edit config.json and set real models, then run `devpair doctor`.")
        payload = {
            "_comment": "EDIT ME: reviewers must be real providers from your config.yaml. "
                        "At least two DIFFERENT model families are required.",
            "reviewers": roster or {
                "claude": {"model": "claude-sonnet-4.6", "provider": "anthropic",
                           "family": "claude", "label": "Claude"},
            },
            "order": list(roster) or ["claude"],
        }
    else:
        payload = {"reviewers": roster, "order": list(roster)}
        log(f"roster: detected {len(roster)} independent families "
            f"({', '.join(roster)})")
        for k, v in roster.items():
            log(f"        {k:8s} -> {v['provider']}/{v['model']}")

    if dry:
        log(f"DRY-RUN would write {cfg_file}")
        return
    state_dir.mkdir(parents=True, exist_ok=True)
    cfg_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    log(f"roster written: {cfg_file}")


# --------------------------------------------------------------------------
def _run_verify(py: str, target: Path, cwd: Path | None, location: str = "installed") -> int:
    """Run a skill's test file. 0 passed, 1 failed, 2 could not run.

    Output is decoded as UTF-8 with replacement: test names carry em dashes,
    and a cp1252 decode error used to surface as "could not run".
    `location` names what was tested, so a staged package is never reported as
    an installed one.
    """
    log(f"verifying the {location} copy: {target.name}")
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    try:
        r = subprocess.run([py, str(target)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=300,
                           cwd=str(cwd) if cwd else None, env=env)
    except Exception as e:
        log(f"verify could not run: {e}")
        return 2
    for line in (r.stdout or r.stderr or "").strip().splitlines()[-3:]:
        log(f"  {line}")
    if r.returncode != 0:
        if location == "installed":
            log("VERIFY FAILED — the skill is installed but not proven working.")
        else:
            log(f"VERIFY FAILED — the {location} copy did not pass.")
        return 1
    log("verify passed.")
    return 0


def _manifest_required(skill_md: str) -> bool:
    """Recognise an explicit opt-in only in the top-level YAML frontmatter."""
    lines = skill_md.splitlines()
    if not lines or lines[0].strip() != "---":
        return False
    for line in lines[1:]:
        if line.strip() == "---":
            return False
        if line.strip() == "requires_manifest: true" and not line[:1].isspace():
            return True
    return False


def _declared_bytes_match(dest: Path, expected_bytes: dict) -> bool:
    """Exact byte equality for every declared file. Text comparison is not enough:
    CRLF and LF copies read as the same text but are different files."""
    return all((dest / n).is_file() and (dest / n).read_bytes() == expected_bytes[n]
               for n in expected_bytes)


def _install_required_manifest(skill: str, manifest: dict, skill_md: str,
                               home: Path, dry: bool, run_verify: bool) -> int:
    """Stage and verify opt-in markdown packages before exposing a new copy.

    Never overwrite an existing non-identical copy: it may contain user changes.
    This deliberately does not support state files, shims or unverified installs.
    """
    category = manifest.get("category")
    files = manifest.get("skill_files")
    verify = manifest.get("verify_skill")
    def safe_component(value):
        return isinstance(value, str) and bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", value)) and value not in (".", "..")
    if (manifest.get("name") != skill or not safe_component(skill) or not safe_component(category)
            or not isinstance(files, list) or not files or not all(safe_component(f) for f in files)
            or len(files) != len(set(files)) or "SKILL.md" in files or "skill.json" not in files
            or not safe_component(verify) or verify not in files or manifest.get("files")
            or not run_verify):
        log("required-manifest package has an invalid or incomplete manifest; refusing installation")
        return 1
    bodies = {"SKILL.md": skill_md}
    for f in files:
        body = fetch(f"{skill}/{f}")
        if body is None:
            log(f"MISSING required skill file: {f}; no active copy changed")
            return 1
        bodies[f] = body
    try:
        if json.loads(bodies["skill.json"]) != manifest:
            log("manifest changed during fetch; refusing installation")
            return 1
    except (ValueError, TypeError):
        log("invalid staged manifest; refusing installation")
        return 1
    hashes = manifest.get("sha256")
    if (not isinstance(hashes, dict) or set(hashes) != (set(bodies) - {"skill.json"})
            or any(not isinstance(v, str) or not re.fullmatch(r"[0-9a-f]{64}", v) for v in hashes.values())
            or any(hashlib.sha256(bodies[n].encode("utf-8")).hexdigest() != digest for n, digest in hashes.items())):
        log("required package content hashes missing or mismatched; no active copy changed")
        return 1
    dest = home / "skills" / category / skill
    skill_root = home / "skills"
    if skill_root.exists():
        candidates = list(skill_root.glob(f"*/{skill}/SKILL.md")) + [skill_root / skill / "SKILL.md"]
        if any(p.is_file() and p != dest / "SKILL.md" for p in candidates):
            log(f"another local copy of {skill} could shadow this package; preserve it and review")
            return 1
    expected_names = sorted(bodies)
    expected_bytes = {n: b.encode("utf-8") for n, b in bodies.items()}
    def installed_state():
        """'absent', 'identical' (exact inventory and bytes) or 'different'."""
        if not dest.exists():
            return "absent"
        if not dest.is_dir():
            return "different"
        present = sorted(p.name for p in dest.iterdir())
        if present != expected_names:
            return "different"
        return "identical" if _declared_bytes_match(dest, expected_bytes) else "different"
    if dry:
        log(f"DRY-RUN would stage, verify and install {dest}; verifier not run")
        log(f"DRY-RUN destination currently: {installed_state()}")
        return 0
    with tempfile.TemporaryDirectory(prefix="hermes-skill-stage-") as root:
        stage = Path(root) / skill
        stage.mkdir()
        for name, body in bodies.items():
            (stage / name).write_bytes(body.encode("utf-8"))
        if _run_verify(sys.executable, stage / verify, stage, "staged") != 0:
            log("staged verification failed; no active copy changed")
            return 1
        state = installed_state()
        if state == "identical":
            log(f"an identical package is already installed: {dest}")
            return 0
        if state != "absent":
            log(f"existing copy differs from this package (extra, missing or changed files); "
                f"preserve it and review before installing: {dest}")
            return 1
        dest.parent.mkdir(parents=True, exist_ok=True)
        # Same-filesystem rename exposes only the complete, verified directory.
        with tempfile.TemporaryDirectory(prefix=".hermes-skill-", dir=str(dest.parent)) as local:
            staged_dest = Path(local) / skill
            shutil.copytree(stage, staged_dest)
            if dest.exists():
                log(f"destination appeared during staging; refusing: {dest}")
                return 1
            os.rename(staged_dest, dest)
        log(f"verified complete skill installed: {dest}")
        return 0


def install(skill: str, dry: bool, run_verify: bool) -> int:
    manifest_raw = fetch(f"{skill}/skill.json")
    manifest = {}
    if manifest_raw:
        try:
            manifest = json.loads(manifest_raw)
        except Exception as e:
            log(f"skill.json is not valid JSON: {e}")
            return 1

    skill_md = fetch(f"{skill}/SKILL.md")
    if not skill_md:
        log(f"no such skill: {skill}  (try --list)")
        return 1

    home = resolve_hermes_home()
    if os.environ.get("HERMES_HOME", "").strip() and not home.is_dir():
        log(f"HERMES_HOME is not an existing directory: {home}; refusing to install into another profile.")
        return 1
    if _manifest_required(skill_md):
        return _install_required_manifest(skill, manifest, skill_md, home, dry, run_verify)
    category = manifest.get("category", "software-development")
    skills_dir = home / "skills" / category / skill
    log(f"hermes home : {home}")
    log(f"skill target: {skills_dir}")

    if dry:
        log(f"DRY-RUN would write {skills_dir / 'SKILL.md'}")
    else:
        skills_dir.mkdir(parents=True, exist_ok=True)
        (skills_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")
        log(f"skill installed: {skills_dir / 'SKILL.md'}")

    # skill_files: supporting docs/patches that live BESIDE SKILL.md (references/,
    # plugin patches), as opposed to `files`, which go to the state dir.
    for f in manifest.get("skill_files", []):
        body = fetch(f"{skill}/{f}")
        if body is None:
            log(f"MISSING skill file declared in skill.json: {f}")
            return 1
        dest = skills_dir / f
        if dry:
            log(f"DRY-RUN would write {dest}")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(body, encoding="utf-8")
        log(f"skill file: {dest}")

    py = sys.executable or ("python" if IS_WIN else "python3")

    # verify_skill: tests that ship beside SKILL.md (a skill with helper
    # scripts but no state dir) still prove the install on every machine.
    # Unlike `verify`, a test run that cannot start is a failure here.
    vs = manifest.get("verify_skill")
    if vs and run_verify and not dry:
        if _run_verify(py, skills_dir / vs, skills_dir) != 0:
            return 1

    files = manifest.get("files", [])
    if not files:
        log("markdown-only skill — nothing else to install.")
        return 0

    state_dir = home / manifest.get("state_dir", skill)
    for f in files:
        body = fetch(f"{skill}/{f}")
        if body is None:
            log(f"MISSING file declared in skill.json: {f}")
            return 1
        dest = state_dir / f
        if dry:
            log(f"DRY-RUN would write {dest}")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(body, encoding="utf-8")
        log(f"installed: {dest}")

    entry = manifest.get("entrypoint")
    if entry:
        write_shim(manifest.get("command", skill), state_dir / entry, py, dry, home=home)

    if manifest.get("needs_reviewer_config"):
        build_reviewer_config(home, state_dir, dry)

    verify = manifest.get("verify")
    if verify and run_verify and not dry:
        target = state_dir / verify.replace("{entry}", entry or "")
        if _run_verify(py, target, None) == 1:
            return 1

    log("")
    log(f"Done. Next: {manifest.get('next_step', 'see the skill README')}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(
        prog="install.py",
        description="Install a skill from the hermes_skills repo onto this machine.")
    ap.add_argument("skill", nargs="?", help="skill name, e.g. dev-pair")
    ap.add_argument("--list", action="store_true", help="list available skills")
    ap.add_argument("--dry-run", action="store_true", help="show actions, change nothing")
    ap.add_argument("--no-verify", action="store_true", help="skip the post-install check")
    a = ap.parse_args()

    if a.list or not a.skill:
        print("available skills:")
        for s in list_skills():
            print(f"  {s}")
        print("\ninstall with:  python3 install.py <skill>")
        return 0
    return install(a.skill, a.dry_run, not a.no_verify)


if __name__ == "__main__":
    sys.exit(main())
