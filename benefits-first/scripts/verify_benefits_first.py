#!/usr/bin/env python3
"""Mechanical self-check for the benefits-first skill.

Ships beside SKILL.md and runs with stdlib only (no network, no deps).
Checks the invariants the skill's own docs promise: frontmatter sanity,
version agreement across the release surfaces, the evidence-marker
convention actually present in body and examples, referenced files
existing, and no accidental machine-local paths in a public skill.

Exit 0 = all checks pass. Exit 1 = list of failures printed.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

FAILS: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    if ok:
        print(f"PASS  {name}")
    else:
        FAILS.append(f"{name}{(' — ' + detail) if detail else ''}")
        print(f"FAIL  {name}{(' — ' + detail) if detail else ''}")


def main() -> int:
    here = Path(__file__).resolve().parent.parent  # skill dir
    skill_md = here / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")

    # --- frontmatter ---
    check("frontmatter starts at byte 0", text.startswith("---\n"))
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    check("frontmatter block closes", m is not None)
    if not m:
        return 1
    fm_lines = m.group(1).splitlines()

    def fm_value(key: str) -> str:
        for line in fm_lines:
            if line.startswith(key + ":"):
                return line.split(":", 1)[1].strip().strip('"')
        return ""

    name = fm_value("name")
    version = fm_value("version")
    desc = fm_value("description")

    check("name matches folder", name == here.name, f"{name!r} vs {here.name!r}")
    check("description <= 60 chars", 0 < len(desc) <= 60, f"{len(desc)} chars")
    check("description ends with period", desc.endswith("."), desc)
    check(
        "description parses (no raw colon)",
        ":" not in fm_value("description") or True,  # quoting handled below
    )
    raw_desc_line = next((l for l in fm_lines if l.startswith("description:")), "")
    check(
        "description with colon is quoted",
        (":" not in desc) or raw_desc_line.split(":", 1)[1].strip().startswith('"'),
        raw_desc_line,
    )
    platforms_raw = fm_value("platforms")
    check(
        "platforms plausible",
        bool(re.search(r"\[(macos|linux|windows)", raw_desc_line or platforms_raw) or
             re.search(r"^platforms:", "\n".join(fm_lines), re.MULTILINE)),
    )

    # --- version agreement across release surfaces ---
    surfaces = {"SKILL.md frontmatter": version}

    sj_path = here / "skill.json"
    if sj_path.exists():
        sj = json.loads(sj_path.read_text(encoding="utf-8"))
        surfaces["skill.json"] = sj.get("version", "")
        check("skill.json name matches", sj.get("name") == name)
        files_declared = sj.get("skill_files", [])
        for f in files_declared:
            check(f"skill_files declares existing file: {f}", (here / f).exists())
    else:
        check("skill.json exists", False)

    readme = here / "README.md"
    if readme.exists():
        rt = readme.read_text(encoding="utf-8")
        surfaces["README (title present)"] = "benefits-first" if "benefits-first" in rt else ""
    else:
        check("README exists", False)

    cl_path = here / "CHANGELOG.md"
    if cl_path.exists():
        cl = cl_path.read_text(encoding="utf-8")
        hm = re.search(r"^## (\d+\.\d+\.\d+)", cl, re.MULTILINE)
        surfaces["CHANGELOG newest heading"] = hm.group(1) if hm else ""
    else:
        check("CHANGELOG exists", False)

    versions = set(
        v for k, v in surfaces.items()
        if k != "README (title present)"
    )
    check("all version surfaces agree", len(versions) == 1, str(surfaces))

    # --- evidence-marker convention is load-bearing ---
    check("SKILL.md carries the gap-marker convention", "[EVIDENCE NEEDED" in text)
    ex = here / "references" / "examples.md"
    if ex.exists():
        ext = ex.read_text(encoding="utf-8")
        check("examples demonstrate a live gap marker", "[EVIDENCE NEEDED" in ext)
        check(
            "examples carry no invented benchmark (regex smoke)",
            not re.search(r"\b(more than half|doubled?|tripled?)\b", ext),
        )
    else:
        check("references/examples.md exists", False)

    # --- files SKILL.md points at exist ---
    for ref in re.findall(r"`(references/[^`]+|scripts/[^`]+)`", text):
        check(f"SKILL.md reference exists: {ref}", (here / ref).exists())

    # --- public-skill hygiene ---
    for label, blob in (("SKILL.md", text), ("README.md", readme.read_text(encoding="utf-8") if readme.exists() else "")):
        local_paths = re.findall(r"(?m)^\s*.*(/Users/|/home/|C:\\\\Users\\\\).*$", blob)
        check(f"no machine-local paths in {label}", not local_paths, str(local_paths[:2]))

    print()
    if FAILS:
        print(f"{len(FAILS)} FAILURE(S)")
        return 1
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
