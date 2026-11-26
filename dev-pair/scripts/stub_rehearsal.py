"""Rehearse a devpair call end-to-end for FREE against a stub backend.

Proves, without one paid attempt and without touching real devpair state:
  * the exact flags the installed devpair passes its backend (argv capture),
  * the real assembled prompt size (an inline followup replays prior turns),
  * whether --expect marker strings appear in the assembled prompt,
  * that the real session file and ledger are byte-unchanged afterwards.

Usage:
  python stub_rehearsal.py [--session NAME] [--devpair PATH] [--python PY]
                           [--real-home DIR] [--expect "M1||M2"] [--timeout S]
                           -- <devpair args verbatim>

Everything after `--` goes to devpair unchanged (mode, --files, --ask, --with, ...).
The session named by --session is COPIED from the real state into a private
DEVPAIR_HOME, so followup-style calls replay the real prior turns. The stub's
canned verdict matches the mode's vocabulary, so devpair ACCEPTS the reply and
the whole path is exercised; any rejection text still proves the argv contract.
Run from the directory you would run the real call from (cwd is inherited).
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

MODE_VERDICT = {
    "review": "Reviewed the attached evidence end to end. No blocking findings; two minor notes above.\nVERDICT: SHIP",
    "verify": "All six passes complete on the attached report.\nVERDICT: APPROVE",
    "critique": "The plan holds together; one sequencing note above.\nVERDICT: PROCEED",
    "alt": "Option A fits the stated constraints better.\nVERDICT: PROCEED",
    "followup": "Each prior finding checked against the revision: RESOLVED.\nVERDICT: PROCEED",
    "debug": "Analysis: the logged ordering explains the failure; instrument the receive path to confirm.",
}


def _default_devpair() -> str:
    """The installed devpair.py: DEVPAIR_DIR, HERMES_HOME/devpair, %LOCALAPPDATA%/hermes/devpair, ~/.hermes/devpair."""
    cands = [os.environ.get("DEVPAIR_DIR"),
             os.environ.get("HERMES_HOME") and str(Path(os.environ["HERMES_HOME"]) / "devpair"),
             os.environ.get("LOCALAPPDATA") and str(Path(os.environ["LOCALAPPDATA"]) / "hermes" / "devpair"),
             str(Path.home() / ".hermes" / "devpair")]
    for c in cands:
        if c and (Path(c) / "devpair.py").is_file():
            return str(Path(c) / "devpair.py")
    raise SystemExit("devpair.py not found: pass --devpair or set DEVPAIR_DIR")


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    argv = sys.argv[1:]
    if "--" in argv:
        i = argv.index("--")
        own, rest = argv[:i], argv[i + 1:]
    else:
        own, rest = argv, []
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--session", help="session name to copy from real state (needed by followup)")
    ap.add_argument("--devpair", default=None,
                    help="devpair.py to rehearse (default: DEVPAIR_DIR, else HERMES_HOME/devpair, "
                         "else %%LOCALAPPDATA%%/hermes/devpair, else ~/.hermes/devpair)")
    ap.add_argument("--python", default=sys.executable)
    ap.add_argument("--real-home", help="devpair state dir holding sessions/ "
                                         "(default: DEVPAIR_HOME, else HERMES_HOME/devpair, else %%LOCALAPPDATA%%/hermes/devpair)")
    ap.add_argument("--expect", help="'||'-separated strings that must appear in the assembled prompt")
    ap.add_argument("--timeout", type=int, default=300)
    a = ap.parse_args(own)
    a.devpair = a.devpair or _default_devpair()
    if not rest:
        print("no devpair arguments after --")
        return 2
    real = Path(a.real_home or os.environ.get("DEVPAIR_HOME")
                or (str(Path(os.environ["HERMES_HOME"]) / "devpair") if os.environ.get("HERMES_HOME") else None)
                or str(Path(os.environ["LOCALAPPDATA"]) / "hermes" / "devpair"))
    real = Path(real)
    if not (real / "sessions").is_dir():
        print(f"real devpair state not found at {real} - pass --real-home")
        return 2
    scratch = Path(os.environ.get("TMPDIR") or os.environ.get("TEMP") or ".") / "devpair-stub-rehearsal"
    if scratch.exists():
        shutil.rmtree(scratch)
    (scratch / "home" / "sessions").mkdir(parents=True)
    watched = [p for p in (real / "invocations.jsonl", real / "current_session") if p.exists()]
    if a.session:
        src = real / "sessions" / f"{a.session}.json"
        if not src.exists():
            print(f"session not found in real state: {src}")
            return 2
        watched.insert(0, src)
        shutil.copy2(src, scratch / "home" / "sessions" / src.name)
    before = {p: sha(p) for p in watched}
    expect = [m for m in (a.expect or "").split("||") if m]
    rec = scratch / "stub-argv.json"
    stub = scratch / "stub_backend.py"
    body = MODE_VERDICT.get(rest[0], MODE_VERDICT["review"])
    stub.write_text(
        "import json, sys\n"
        "a = sys.argv[1:]\n"
        "z = a[a.index('-z') + 1] if '-z' in a else ''\n"
        "expect = " + repr(expect) + "\n"
        "open(r'" + str(rec) + "', 'w', encoding='utf-8').write(json.dumps("
        "{'argv_chars': sum(len(x) + 3 for x in a), 'z_chars': len(z),"
        " 'flags': [x for x in a if x.startswith('-')], 'z_head': z[:400],"
        " 'expect_hits': {m: (m in z) for m in expect}}))\n"
        "print(" + repr(body) + ")\n", encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME")}
    env.update(DEVPAIR_HOME=str(scratch / "home"), DEVPAIR_HERMES_CMD=f'"{a.python}" "{stub}"',
               PYTHONIOENCODING="utf-8")
    try:
        r = subprocess.run([a.python, "-B", a.devpair, *rest], env=env, cwd=os.getcwd(),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=a.timeout)
        print(f"devpair exit {r.returncode}")
        print("stderr tail:", r.stderr[-700:].replace("\n", " | "))
    except subprocess.TimeoutExpired:
        print(f"devpair TIMED OUT after {a.timeout}s")
    print("devpair.py sha16:", sha(Path(a.devpair))[:16])
    print("stub argv:", rec.read_text(encoding="utf-8") if rec.exists() else "STUB NEVER CALLED")
    after = {p: (sha(p) if p.exists() else None) for p in watched}
    print("real state untouched:", after == before)
    print("scratch (self-cleans in 24h):", scratch)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
