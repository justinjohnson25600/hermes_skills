# Changelog

## 1.0.8 — 2026-11-26

Consolidates the fleet's honed field variants (three distinct "1.0.8"s, a fleetops 1.0.16, and five pre-1.0.7 estate lineages) into one canonical release (+0.0.1 on published 1.0.7; field labels are not releases). Also ships the db75aac security redaction of `scripts/check_estate_parity.py` and `CHANGELOG.md` to the installed base, which that commit changed without a version bump.

### Checker (scripts/quality_gate.py 1.0.2 → 1.0.3)

- `--response` prose is now scanned with the full CJK drift range, closing a field-verified gap where a two-character drift control passed the response-only CLI while the artefact control failed with two `cjk-drift` findings. Quoted/fenced regions are stripped first so quoted user text is not flagged. Three new contract tests pin the behaviour (response drift blocks; quoted drift does not; artefact drift still blocks after the shared-helper extraction).
- Fixed catastrophic backtracking in `FOOTER_LOOSE` (pre-existing since 1.0.7): the nested `(?:[*_#>\-]+[ \t]*)*` quantifier hangs the gate indefinitely on any input containing a long decorative run that never reaches "Verified:" — measured on the checker's own `# ----` comment dividers, where a self-scan never terminated. The flattened single-character repetition matches the same strings with linear backtracking; a regression test scans a 90-dash divider through both the response and artefact paths under the suite's subprocess timeout.

- Output is UTF-8 on every platform (`stdout`/`stderr` reconfigured at start). On Windows a piped stdout defaulted to cp1252: `--json` output was not UTF-8 and a CJK finding raised `UnicodeEncodeError`, so published 1.0.7 failed 4 of its 8 contract tests there while passing on macOS. Found by running the suite on a Windows agent before publishing.

### SKILL.md (1.0.7 → 1.0.8)

- Generic wording: the owner's name and a client report type in SKILL.md and `references/verification-actions.md` are now "the user" or neutral terms. Frontmatter gains `author`, `license` and `metadata.hermes` tags/related_skills.

- Verification actions gained thirteen in-page capsules and a new **Test-run adjudication** section in the reference: chained exit codes (a later passing command must not mask an earlier failure), nested-result persistence before saved/completed flags, fix-forward invalidates all prior verdicts, browser-stage counting within test-scope claims, unpacked-archive member inventories, probe-vs-boundary adjudication, full-source parsing over truncated terminal display, producer-side repair of generated artefacts, mutating the representation a guard actually consumes, tool timeouts as unknown execution status, write postconditions with authoritative-insert read-back and spool/journal stores, acknowledgement bound to the notice generation it closed, and independent identity assertions against full digests. The reference section carries the full receipts: native unittest identity matching, count-floor reconciliation against a measured baseline, background-suite adjudication from the run's native receipt, executor-model attribution from recorded identity, duplicate-completion-callback reconciliation and scratch-namespace isolation before parallel runs.
- New "Approved branding and theme assets" section (4 rules) with a matching 8-step recipe in the reference: approved masters, theme variants, licence scope, identity/presentation separation.
- Deployed-code acceptance item 4 now requires sorted `relative path → SHA-256` maps of tested runtime vs final package, subsuming the old freeze-and-compare wording.
- The checker invocation example resolves the skill directory from `skill_view`'s returned path instead of a hard-coded Windows profile path; category folders and profile locations are not part of the checker's interface.
- Five pre-1.0.7 estate lineages (jj-amd chef/metabolic/vo2max/sportgenereports, hermes-windows business-automation, jack-prodesk) are retired by this consolidation: their remaining content was either already in 1.0.7 or estate-specific (operator trigger phrases, domain gate names, private tooling). Old lineage copies with "closest=1.0.7, −25/−30 lines" are stale ancestors lacking later content, not intentional deletions.

### references/verification-actions.md

- New sections: "Test-run adjudication" (6 receipts), "Durable stores and acknowledgements" (5 receipts), "Branding assets and theme variants" (8-step ordered recipe), "UI services and other transient servers" (fresh-process probe on an ephemeral port, bound URL from process stdout, health-endpoint fetch, handle-based termination), "Uncached formatter verification" (fresh cache file outside the tree, token-stream comparison for formatter-only repairs).
- The partial-run checklist now names `python -m py_compile` and `pyproject.toml` dependency sanity alongside the PHP tooling.
- Genericised estate flavour carried since the 1.0.7 landing, using the field's own generic wording (jack-prodesk copy): "Justin's stack / his Plesk-hosted DBs" → "real stacks: application code needing a hosted database"; the "Plesk behaviour" and "Figurs is PostgreSQL" bullets → "Thinly documented platforms" and a generic database-dialects bullet.

## 1.0.7 — 2026-11-03
- Landed the estate-honed 1.0.x line as canonical (from windows-node-c winexpert/two other profile copies; owner decision 2026-11-03: land the newest honed line).
- Adds references/desktop-integration-verification.md and scripts/check_estate_parity.py (estate parity check).
- 0.1.x line remains history below.

All notable changes to quality-guard. Semver; every published change bumps the patch number.

## 0.1.1

### Verification discipline

- Hold unsafe outward delivery/activation when a required check is unavailable, including unattended work. Escalate the specific gap; continue unrelated authorised work.
- Treat the footer as a self-report, not execution proof. Execute the actual CLI/artefact; distinguish source, built/installed, native-host and live integration evidence.
- Independently check destructive-action ownership/blast radius. Repair generating sources, rebuild and recheck final facts/bytes after style or assembly changes.
- Use available tools and authoritative documentation for the installed/pinned version. Supplied material establishes source fidelity, not automatic external factual truth.
- Delegate only demonstrated domain-gate coverage. Preserve generic concurrency, package/index and exact-byte safeguards, without private integration recipes or estate policy.
- Keep operator records separate from client content without concealing recipient-facing limitations. Retain legitimate qualifications and requested multilingual output.

### Optional mechanical helper

- New standard-library-only Python 3.8+ `lint`, `run` and `verify` commands. Every result explicitly leaves `readiness: not_assessed`; no truth detector, automatic send hook, language blacklist or estate-parity checker.
- Check terminal filled records and obvious leakage into supported client text/Markdown/simple HTML. Explicit encoding/format/size errors; ASCII-safe JSON for Windows pipes.
- Run only an explicit approved argument vector, without shell/stdin. Refuse bad inputs/existing receipts before execution; monitor timeout/output limits and terminate the owned child tree headlessly.
- Record actual completion/exit status, output hashes/counts and before/after artefact manifests, never raw argv/output. Verify only explicitly approved receipt/artefact inputs; detect failed/incomplete checks and changed final bytes.
- Document that receipts are forgeable local records, not authentication or proof of semantic readiness; the runner is not a sandbox or detached-process containment system.
- Independent review added regressions for excessive JSON nesting, special-file hangs and uncapped reads. Return structured input errors, reject non-regular text/receipt files and cap the actual read, not only metadata size.
- Correct the process boundary: completion/output accounting is direct-child-only. Explicit scope fields are required in receipts; any ordinary or detached descendant surviving its parent remains unassessed. Commands must wait for their own checks; no process-tree completion claim.

### Packaging and documentation

- Short, discoverable frontmatter; consistent patch-only version bump. Declare both helper and offline suite in the installer manifest, with `verify_skill` installation checks.
- Expanded human README: scanned Hub/tap installation, command examples, formats, privacy, exit codes, limits, acceptance and troubleshooting. Support files are explicitly linked for complete URL installs.
- [VERIFICATION.md](VERIFICATION.md) records executed platform/guard qualification separately from simulation, semantic readiness, publication and rollout.

## 0.1.0

- Initial public release, landed from the live authoring copy.
- Risk tiers (internal / published low-stakes / relied-upon), claim-type → mandatory-action
  table, escalation ladder (verify → qualify → ask → deliver flagged), and the terse
  verification footer as the observable proof the gate ran.
- Genericised from the private original: machine-specific trigger phrases, stack names and
  internal domain gates removed; references extended to cover the same edge cases generically.
