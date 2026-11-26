# Changelog

## 1.2.19 — 2026-11-26
- Gate fixes from field variants: the verdict parser tolerates Markdown emphasis markers (`**Verdict: SHIP**`), and scoped severity tags (`[BLOCKER: pilot]`, `[CRITICAL-x]`) count as blockers (plural `[BLOCKERS]` headings still do not).
- `--dry-run --json` now emits one parseable JSON preflight object (driver, reviewer, independence, fallbacks, coverage, cap) instead of the human text header.
- New `scripts/split_packet.py`: split a long document into cap-respecting devpair evidence parts (packed lines, section-boundary cuts) — honed on 6 copies in the field.
- SKILL.md consolidated from honed field copies: standing-directive counts as asking; same launch env/cwd for dry run and paid call; followup loop-authority rules; named final decider; per-entry roster `reasoning`; probe every named reviewer slot before a paid panel; stale evidence bundles; session reviewer pinning after a failed run; ad-hoc `--with` has no fallback; run at the requested effort; verdict/severity formatting pitfalls; images→text dossiers; total-packet cap and excerpt splitting; wrapper/multi-line-flag dangers; subscription OAuth lanes.
- references/field-notes.md: stderr session-id anchoring for direct seats, exit-nonzero-after-success recovery, scoped-tag/raw-text triage, plan-included probe signal, dry-run text-vs-JSON history.
- Restored from field copies that a `--replace-honed` rollout deleted (recovered from nightly backups, sha256 equal to the curator ledger's final hash): `references/orchestrated-fix-rounds.md` (executor prompt skeleton, between-round procedure, budgeting; one project-specific section kept out) and `scripts/stub_rehearsal.py` with its test (free end-to-end rehearsal of a call against a stub backend; the default devpair path is now resolved instead of a machine-local path).
- `scripts/split_packet.py` ships beside SKILL.md, where SKILL.md points: declared in `skill_files` (it was under `files`, which installs into the code directory).

## 1.2.18 — 2026-11-15
- references/opus_bridge.py: mediated Anthropic reviewer backend honed on a Windows worker (key from ANTHROPIC_API_KEY at runtime, route receipt per call; never embedded). Landed so the held canonical copy can update.

## 1.2.17 — 2026-11-15
- SKILL.md synced from the honed live copy.

## 1.2.14 — 2026-11-02
- SKILL.md synced from honed live copy on hermes-dev.

## 1.2.10 — 2026-10-31
- Honed live guidance landed (SKILL.md resync from hermes-dev).

## 1.2.9 — honed live guidance landed (sequential co-development chains) (2026-10-30)
- SKILL.md synced from the honed live copy on hermes-dev (the controller box).
 — dev-pair

Semver, newest first. Patch increments (+0.0.1) per published change.

## 1.2.8 — 2026-10-20

Documentation only: no code or behaviour change (`devpair.py` and
`test_devpair.py` are byte-identical to 1.2.6). Folds in guidance that installed
copies of the skill had learned in real use but that was never published, so
those copies can follow releases again. Version 1.2.7 is skipped because an
unpublished installed copy already carried that label.

- **SKILL.md:** named fallback ladders and the closeout state; calling the
  shim by full path from an agent terminal; dry-run before a named-model gated
  run; `debug` has no approval verdict; reviewing a workflow rather than one
  file; stop when a requested gate fails; a new *Converging a multi-round
  review* section; `--gate` passes `SHIP AFTER FIXES`; one verdict value per
  review; finding the route receipt in `--json`; `HERMES_PROFILE` with a
  profile in `DEVPAIR_HERMES_CMD`; wedged-attempt reruns; false citation flags
  for evidence outside the tree; authorised call counts versus loops; packets
  of planning documents only; proprietary material is not redacted.
- **New `references/field-notes.md`:** isolated route probes, silent fallback,
  exhausted credential pools, custom-provider receipts, forbidding fallback for
  one run, packet budgeting and splitting coupled documents,
  dependency-complete evidence, scrub collisions, git-object packet builders,
  byte-exact packet archives, LF/CRLF hashes, UTF-8 readers on Windows,
  effective context window and compaction, manual session-store recovery,
  before/after evidence and finding classes to pre-empt.

Known issues documented here, not yet fixed in code (each needs its own
release with tests):

- Assigned-secret redaction also rewrites ordinary code such as
  `run(secret=secret)`, so reviewers can see broken evidence.
- A `VERDICT: TOKEN` line beneath a separate verdict heading is not parsed;
  the gate fails closed.
- The route receipt reads a profile's session store only when
  `HERMES_PROFILE` is set, not when the profile is named with `-p` inside
  `DEVPAIR_HERMES_CMD`.
- The suite's git fixtures inherit `GIT_DIR`. Run under a git hook from a
  linked worktree, they committed into the real repository and set
  `core.bare=true`. The repo's pre-push hook now strips `GIT_*` before running
  the gate; the fixtures themselves still need to.

## 1.2.6 — 2026-10-20

A finished review is no longer thrown away when the Hermes launcher prints
nothing. Found when a gpt-6.1-sol critique on Windows completed (usage file
written, reply saved in the session store) while devpair reported "no output
from reviewer" and exited 1.

- **Windows uses the installer's CLI instead of a virtualenv launcher.** PATH
  listed `hermes-agent\venv\Scripts\hermes.exe` first. Given the same one-word
  `-z` prompt, that launcher exited with nothing on stdout or stderr, while
  `<hermes-home>\bin\hermes.exe` printed the reply. When PATH resolves to a
  `Scripts\hermes.exe` launcher, or to nothing, devpair now uses
  `<hermes-home>\bin\hermes.exe` if it exists; a profile home resolves to the
  root's `bin`. A deliberate shim on PATH and `DEVPAIR_HERMES_CMD` still win,
  and POSIX resolution is unchanged.
- **A completed but silent turn is recovered, loudly.** When an inline run
  exits 0 with nothing on stdout or stderr, yet its own usage report says the
  turn completed with output tokens, devpair reads that session's last
  assistant reply read-only from the Hermes session store. The receipt records
  `recovered_from: session-store` and carries a warning that names the fix.
  An incomplete or token-less turn is never recovered.
- **The failure names its cause.** "no output from reviewer" now goes on to
  say the backend exited 0 but printed nothing, and how to point
  `DEVPAIR_HERMES_CMD` at a CLI that relays its output.
- **`devpair doctor` warns** when the backend command is a virtualenv
  launcher and the installer's CLI exists.
- **Tests.** Six new regression tests: 110 tests, 605 checks. The check count
  is now the same on every platform, because the release gate compares it with
  the docs; platform-specific branches carry the same number of checks.

## 1.2.5 — 2026-10-19

Documentation only; no code change. Landed from the live authoring copy, where
these lines had been honed but never published (the release gate flagged them).

- **Editing the reviewer roster:** back up `config.json` first, declare `family`
  on entries whose names do not reveal it, then confirm with `devpair doctor` and
  a `--dry-run` that names the driver.
- **A review that answers but never returns:** set `DEVPAIR_PROMPT_TRANSPORT=file`
  and repeat the dry run; the `--query-file` path exits cleanly.

## 1.2.4 — 2026-10-11

Four defects found while rolling 1.2.3 out to eleven machines. No interface
changes; session names gain four characters.

- **The Windows command no longer dies when Hermes updates.** `devpair.cmd`
  named one interpreter, and a Hermes update that replaced its environment
  left the command pointing at a deleted `python.exe` ("The system cannot find
  the path specified"). The shim now falls back the way the POSIX one always
  has: the recorded interpreter, then the git-install venv, then whichever
  managed environment the Hermes home has now, then the `py` launcher.
  (Installer change in `install.py`; reinstall to get the new shim.)
- **The test suite runs on machines without git.** Seven tests build a
  throwaway repository; on a machine without git the first `git init` raised
  `FileNotFoundError`, the suite aborted with no summary, and the installer
  recorded no result at all. Those seven now skip with a `[skip]` line and a
  summary of what was skipped; every other check still runs. A static check
  fails if a future test runs git without the guard (red on 1.2.3: all seven
  named).
- **Session names cannot collide within a second.** The random suffix was 16
  bits, so 20 names generated in the same second collided about once in 500
  tries (measured: 4 in 2,000) — a real, if rare, way for two unpinned runs to
  share a session. It is now 32 bits, and a check pins the width.
- **The test suite no longer writes to your real dev-pair state.** A test that
  launched `devpair.py` as a child process built its environment from the
  parent's alone, so every suite run (every install verify, every fleet deploy)
  appended eight "unattributed" verify attempts, a session and a
  `current_session` entry to the REAL state. Those attempts counted against
  `daily_cap` and appeared in `devpair audit` as real reviews: on the
  development machine, 288 of one day's 292 recorded attempts were test runs.
  The suite now points itself and every child at a throwaway `DEVPAIR_HOME`,
  the offending test isolates explicitly, and a closing check fails if any
  record or session from the run reached the real state (red with the fix
  removed: 9 items). Records written by earlier runs stay where they are,
  because the ledger is append-only; they are recognisable by
  `requested_by: unattributed` and a temp-directory `cwd`.
- **Verify output is decoded as UTF-8** by the installer, so a test name with
  an em dash can no longer turn a passing run into "verify could not run" on a
  Windows console code page.

## 1.2.3 — 2026-10-11

Run identity for callers, isolated state, and two warnings that used to be
silent. New JSON and ledger fields are additive; the audit table gains a
trailing column. Nothing existing changes meaning.

- **Every result names its run.** `--json` output, the saved session turn, the
  human footer and the `FAILED` line (when no backend answered) now carry the
  `run_id`, and each ledger attempt records the session it was reserved under.
  `devpair audit` shows a session column and `audit --json` includes the field.
  Before this, a script that launched several reviews had to match results to
  ledger records by working directory and time window, which is guesswork once
  two runs overlap: the ledger had no session name and the JSON had no run id.
  Found while building a skill that orchestrates several co-developer reviews.
- **`DEVPAIR_HOME` isolates dev-pair's state** (config, ledger, sessions)
  without changing which Hermes home the reviewer runs under, so a test harness
  can use a throwaway ledger and `daily_cap` instead of the real ones.
- **A `HERMES_HOME` that names a missing directory is reported**, once per
  process on stderr. It was already skipped in favour of the next candidate, but
  silently, and a fallback that flips back once the directory appears splits the
  ledger (and with it the daily cap) across two homes.
- **Partial evidence is announced on stderr even without `--gate`**, as
  `EVIDENCE PARTIAL`, the same way a route mismatch is. A `--json` consumer
  previously saw it only if it read the `coverage` field.
- **Docs:** the evidence caps (`--plan` file 30,000 characters, each `--files`
  entry 24,000, the whole packet 90,000, cut from the middle) are now a SKILL.md
  pitfall, with the split-into-`--files` workaround; so is matching by `run_id`.
  SKILL.md also gains a **"More than one reviewer (a panel)"** section, learned
  running a two-reviewer panel through two rounds: name each reviewer and give it
  its own `--session` (the implicit project session would feed reviewer two the
  first critique), launch them in parallel, write your own findings before
  opening theirs, run round two as a `followup` on each reviewer's own session,
  probe every claim about real tools after triage, and mark anything added after
  the last review as unreviewed. The rate-limit pitfall now says to spend the
  paid review only once a cheap probe answers. `references/offline-assessment.md`
  points fixtures at `DEVPAIR_HOME`.

Considered and deliberately left alone: dev-pair resolves the Hermes home twice,
once for its own state and once (`_hermes_home`) to find the reviewer's
`state.db` for route receipts. They look like duplicates but are not. The second
mirrors how the `hermes` subprocess resolves its own home (`HERMES_HOME` as
given), so merging them would point receipt lookups at the wrong `state.db` in
exactly the misconfiguration this release now warns about.

Tests: 3 new regression tests, 21 checks. Red→green: 16 of the 21 fail against
1.2.2, and the other 5 are controls that must pass either way. macOS: 580
passed, 0 failed (559 before). Windows: 584 passed, 0 failed (563 before).

Caught on Windows before release: the first cut printed the `HERMES_HOME`
warning at import time, before `main()` switches the streams to UTF-8, so the
console code page encoded it (cp1252 turns the em dash into byte 0x97) and a
caller decoding stderr as UTF-8 crashed. That aborted the Windows suite with no
summary line while macOS was green. Import-time warnings are now queued and
printed once output is UTF-8, and a regression check asserts the warning decodes
intact.

## 1.2.2 — 2026-10-07

Test-harness reliability fix. No change to shipped behaviour; `devpair.py` is
untouched.

- **A temp-dir cleanup race no longer destroys most of the suite.** Every
  `tempfile.TemporaryDirectory()` in the tests is now a `_temp_dir()` helper
  that removes the directory with `ignore_errors=True`. On Windows a file still
  held open by a child process cannot be unlinked, so cleanup raised
  `PermissionError [WinError 32]` on `current_session.lock` *from `__exit__`* —
  which escaped the test, killed the interpreter, and discarded every check not
  yet flushed.

  Two things made it hard to see. Because stdout is block-buffered when
  redirected, three different nodes all reported the SAME truncated count (a
  buffer boundary, not a test boundary) and no summary line — so the fleet
  deployer recorded `tests=-` and those installs went unverified while looking
  installed. And it is intermittent: the same node completed under one
  invocation and aborted under another.

  Verified red→green on a reproducing node: 352 checks / aborted / 2
  `PermissionError`s → **563 passed, 0 failed, 0 errors** — 211 checks of signal
  recovered. macOS unchanged at 559. Leaking a temp dir is harmless; losing the
  signal is not. `ignore_errors` also keeps the helper working on Python 3.8,
  which predates `TemporaryDirectory(ignore_cleanup_errors=...)`.

## 1.2.1 — 2026-10-07

Test portability fix. No change to shipped behaviour; `devpair.py` is untouched.

- **The suite no longer depends on `bash` being a working shell.**
  `test_sh_surfaces_failure` drove `sh()` through `["bash", "-lc", ...]`. On a
  Windows box where the WSL stub (`WindowsApps\bash.exe`) precedes Git Bash on
  `PATH`, that stub answers every invocation with UTF-16LE "Windows Subsystem for
  Linux has no installed distributions" / "A connection attempt failed" and
  exit 1, so five checks failed on one node and four on another — while a third
  node passed purely because Git Bash happened to come first. The checks now run
  through `sys.executable`, which exists and behaves identically everywhere; the
  seam under test (stdout, stderr and exit-code surfacing) is unchanged.
  Verified red→green on both affected nodes: 558/563 → 563 passed/0 failed, and
  4 failures → 0. Check count is unchanged on macOS (559; the 4-check difference
  from Windows is the platform-guarded `_fits_inline` argv-limit checks).

  Production code was never affected: `--cmd` already selects `cmd /c` on
  Windows. This was a defect in the test's own portability, of exactly the class
  `references/cross-platform-python-portability.md` describes — a green suite on
  the origin OS is evidence about the origin OS only.

## 1.2.0 — 2026-10-06

Security and accounting release. Every change was developed test-first (each new
test was red against 1.1.22) and reviewed by `zai-indirect/glm-5.3` through
dev-pair itself; all findings were fixed. 99 regression tests (563 checks).

- **SECURITY — the reviewer really is read-only now.** 1.1.22 launched it with
  `-t ""`, which Hermes reads as "use the configured toolsets": the reviewer had
  terminal, write_file, patch and delegate tools under YOLO approvals. It now gets
  an explicit zero-tool toolset (`context_engine`, override `reviewer_toolset`)
  and `--ignore-rules`, so the operator's SOUL/memory/AGENTS.md are not sent to a
  third-party model. Hermes refuses an unknown toolset name rather than widening.
  The operator's session env (YOLO, resume, model overrides) is scrubbed.
- **Fail-closed enforcement.** `config.json` is read strictly on paid paths:
  absent = no limits, valid = enforced, anything else refuses. Every attempt —
  fallbacks and `doctor --live` probes included — is reserved in the ledger before
  the call and gets an outcome record after it. A ledger lock held past 30 s
  refuses the attempt instead of spending outside the cap.
- **`doctor` is free by default** (static: config, roster, CLI, toolset, zero model
  calls). `doctor --live --requested-by WHO` probes each backend as a capped,
  ledgered paid attempt.
- **Transport.** Prompts past the Windows command-line limit go through a private
  temp file to `hermes chat -Q --query-file --format stream-json`; an oversize
  inline prompt says "too large", never "CLI not found". Timeouts kill the whole
  reviewer process tree.
- **Route receipts.** Every attempt records requested vs REPORTED provider/model
  (from `--usage-file`, or Hermes' session store for file transport):
  `reported-match` / `reported-mismatch` (shouted on stderr) / `unknown`.
- **Evidence-aware gate.** A harness manifest records clipped sections, omitted
  files, failed git calls, the paths sent and a packet sha256. `--gate` fails an
  approval on partial evidence unless `--allow-partial` (then labelled PARTIAL);
  unknown coverage always fails. Citations are checked against the packet;
  `--strict-citations` makes them blocking. `--dry-run` shows coverage up front.
- **Sessions.** Names are contained (no paths, `..`, device names); the implicit
  session is per project; concurrent appends are locked (a timed-out lock saves
  the paid turn to a sidecar rather than writing unlocked); unparseable files are
  quarantined; all stored turns are redacted on load. `prune --redact` rewrites
  old sessions; `prune` also sweeps stale sidecars but never a live lock.
- **Prompt crossover from LLM Council** (no extra calls): neutral framing, stakes
  on every BLOCKER/MAJOR, and a closing CONFIDENCE / flip condition / falsifier.
  Short verdict-less replies ("let me check the repo first…") are failed
  attempts, not reviews.
- **The suite can no longer make a live call.** It is run directly by `install.py`
  and `check_consistency.py`; one 1.1.22 test launched the real `hermes` with an
  invalid provider, and current Hermes falls back to a working provider — a paid
  call on every install. The suite now forces a local no-network stub at import.
- **Benchmark.** Same reviewer, 6 seeded defects + 2 clean changes, 2 rounds:
  seeded-defect recall 9/12 (1.1.22, run through a zero-tool shim) → 12/12;
  approve-on-buggy 3/12 → 1/12; false positives 0/4 → 0/4.

Upgrading: old sessions load (redacted); run `devpair prune --redact` once. Old
ledger lines still count. `install.py` now also installs `skill_files` (the
`references/offline-assessment.md` guide).

## 1.1.22 — 2026-08-30

Fixed a test that passed for the wrong reason on Windows, found when the fifth
agent joined the fleet.

`test_missing_hermes_binary_is_soft_failure` hid the CLI by emptying `PATH`.
That is not enough on Windows: CreateProcess searches the launching
executable's own directory first, and Hermes ships `hermes.exe` beside the venv
`python.exe` that runs the suite. The reviewer really launched and failed later
with `Unknown provider 'p'`, so the test was reading a live CLI error while
claiming to prove the missing-binary path. It now also pins
`DEVPAIR_HERMES_CMD` to a path that cannot exist, which no lookup rule can
resolve. Verified on the affected box: 365/366 -> 366/366.

## 1.1.21 — 2026-08-30

Documentation-only. No behaviour change; 366 checks unchanged.

- **Retracts a claim made in 1.1.20's notes and in three source comments.** They
  said a Kimi K3 review had cited "fifteen findings against files it had never
  been sent". Re-checked against the packet that was actually sent: most of those
  line numbers came from a grep dump inside the evidence file I supplied, so the
  citations were legitimate. One claim in that review was invented; the rest were
  misattributions and arguments from absence. Its central finding — the test
  count — was correct, and matched the other reviewer independently.

  The prose-anchor gap fixed in 1.1.20 is real and remains fixed. What was wrong
  was the story told about how it was found.

## 1.1.20 — 2026-08-30

Found by a cross-model documentation review, in two different ways: one reviewer
reported a real error, the other demonstrated a hole by failing.

- **Claim verification missed prose-style anchors.** `verify_claims` matched only
  `file.py:438`, never `file.py line 438` — and reviewers write both. Every prose
  citation was therefore cleared unchecked, including ones naming files outside
  the packet, which is the exact case this function exists to catch. Both forms
  are now checked.

  *Correction to an earlier draft of this entry:* it said a Kimi K3 review had
  "produced fifteen findings against files it had never been sent". That was
  wrong and is retracted. Most of those line numbers appeared inside a grep
  dump in the evidence file I supplied, so the citations were legitimate, and
  the review's central finding (the test count below) was correct. One claim in
  it was genuinely invented; the rest were misattributions and reasoning errors.
  The defect fixed here is real and was found via that review — but the review
  was not fabricated, and characterising it that way was an unreproduced
  conclusion of exactly the kind this tool is meant to prevent.

- **The `--gate` severity vocabulary was undocumented per mode.** `verify` emits
  `[CRITICAL]` while every other mode emits `[BLOCKER]`. The gate has always
  counted both, but dev-pair's SKILL.md said only `[BLOCKER]`, so an agent
  reading it could believe a verify report full of `[CRITICAL]` findings passes.
  Now a mode-to-severity table. (GPT-5.6 Luna.)

- **`DEVPAIR_HERMES_CMD` had no quoting contract.** Documented as "a full command
  prefix" with one POSIX example. It now states that devpair splits the value
  itself (no shell, no globbing, no expansion), that you quote the individual
  path and never the whole value, that backslashes survive, and gives POSIX and
  Windows examples — each verified against the parser rather than assumed.

- **Corrected test counts.** The docs claimed 70 registered tests; the suite
  registers 68 at 1.1.19. The per-version chain in this changelog was
  reconstructed from git and corrected: 1.1.15=66, 1.1.16=66, 1.1.17=67,
  1.1.18=67, 1.1.19=68. Found independently by BOTH reviewers — GPT-5.6 Luna and
  Kimi K3 — which is the strongest signal a cross-model pass can give. The claim
  was mine.

- **Paid-call examples are labelled as abbreviated**, since the line after them
  calls `--driver` and `--requested-by` mandatory while the examples omit both.

Tests: 68 → 69 (360 → 366 checks).

## 1.1.19 — 2026-08-30

Everything below was found by staging to a Windows agent and running the suite
THERE before publishing — the step whose absence let 1.1.16 and 1.1.17 ship
broken. Verified 360/360 on macOS and Windows.

- **devpair crashed on a legacy console, after spending the money.** Every
  banner uses box-drawing characters; a Windows console defaults to cp1252,
  which cannot encode them. The reviewer answered, the paid call was ledgered,
  and *then* `UnicodeEncodeError` killed the process while printing the result.
  The worst possible ordering: charged, and no report. stdout/stderr are now
  reconfigured to UTF-8 with `errors="replace"` at startup.

- **`DEVPAIR_HERMES_CMD` mis-parsed real Windows paths.** Neither shlex mode is
  correct alone: `posix=True` eats backslashes as escapes, `posix=False` leaves
  quote characters inside the token. Now split with backslashes preserved, then
  one balanced quote pair stripped per token, so both quoting styles work
  everywhere. Pinned by a test that round-trips `sys.executable` under single
  quotes, double quotes, and bare.

- **The gate test wrote its own stub in the locale encoding.** `write_text()`
  without `encoding=` is cp1252 on those boxes, so a reply containing an em-dash
  produced a stub Python refused to parse. The stub never ran and every gate
  assertion failed — the exact symptom, three releases running, that looked like
  a devpair bug and was not.

Tests: 67 → 68 (351 → 360 checks).

## 1.1.18 — 2026-08-30

The 1.1.17 fix was right about the cause and incomplete about the remedy; the
fleet said so.

- **`DEVPAIR_HERMES_CMD` overrides the backend command.** PATHEXT resolution
  (1.1.17) is necessary but not sufficient: a `.cmd` shim still could not be
  launched reliably on the Windows agents. Rather than keep guessing at shim
  mechanics, the backend command is now overridable as a full prefix —
  `DEVPAIR_HERMES_CMD="/usr/bin/python3 /opt/hermes/cli.py"` — which also serves
  the real cases of Hermes behind a venv launcher, a container shim, or a path
  PATH does not reach.

- **The end-to-end gate test no longer depends on OS shim rules.** It delivered
  its stubbed backend as an executable file on PATH, and "executable" means
  different things per platform — which is precisely why it passed on macOS and
  failed on every Windows box for two releases running. It now uses the override
  above to run the current interpreter directly, so it works anywhere Python
  does, and exercises a documented feature while it is at it.

Tests: 67 (347 → 351 checks).

## 1.1.17 — 2026-08-30

A real Windows defect, surfaced by fixing the test that was hiding it.

- **devpair could not invoke a `.cmd`/`.bat` shim on Windows.** `run_reviewer`
  passed a bare `"hermes"` to `subprocess.run`, which on Windows reaches
  CreateProcess — and CreateProcess only ever appends `.exe`. It never consults
  `PATHEXT`. So the shim that this skill's own manual-install section tells you
  to put on PATH was invisible to it: every review would soft-fail with "no
  reviewer backend answered" on any box where `hermes` is a shim rather than an
  `.exe`. The estate boxes happen to ship `hermes.exe`, which is why it went
  unnoticed. Now resolved through `shutil.which`, which walks `PATHEXT`, falling
  back to the bare name so a genuinely missing binary still soft-fails as before.
  `shutil` was also not imported — the first fix would have been a NameError on
  every review.

Tests: 66 → 67 (344 → 347 checks).

## 1.1.16 — 2026-08-30

Found by deploying 1.1.15 to the fleet and reading the check COUNT, not the
"0 failed" line.

- **The new end-to-end gate test was macOS-only, and failed silently as a
  count.** It wrote the stubbed backend to an extensionless file with a
  `#!` line. On Windows `PATHEXT` governs what is executable from PATH, so
  `hermes` was never found, the real binary was never reached either, and all
  eight gate assertions failed on every Windows box — 336 checks against 344 on
  macOS. The stub is now a `.cmd` shim delegating to a `.py` payload on Windows
  and a `/bin/sh` shim elsewhere.

- **One assertion had been passing for the wrong reason.** "backend failure is
  exit 1" was green on Windows *because* the stub was missing — every case was a
  backend failure. The test now stops with an explicit failure if the stub was
  never invoked, instead of emitting a wall of vacuous passes; a check that can
  only pass when the harness is broken is worse than no check.

No behaviour change to devpair itself. Tests: 66 (344 checks) on every platform.

## 1.1.15 — 2026-08-30

Two defects found by GPT-5.6 Terra during a `verify-results` review, both
reproduced with a falsification harness before being fixed.

- **Redaction covered only one of five prompt blocks.** `redact_secrets()` ran
  inside `gather()`, which scrubs the gathered evidence — but `build_prompt()`
  assembles four more blocks around it, and `--ask`, `--focus` and the replayed
  prior turns went to the third-party API in clear. The session-replay path was
  the worst of the three: a reviewer that quoted a credential back at you in
  turn 1 re-sent it verbatim on every later turn of the session, so one exposure
  became one per turn. Redaction now runs on the fully assembled prompt, which
  is the only placement that covers every block including ones added later, and
  a stderr note tells you when something was caught in your question rather than
  in the evidence. The redactor is idempotent (its patterns skip existing
  `[REDACTED:...]` markers), so already-scrubbed evidence is not double-counted,
  and a new test pins that the role/shape templates survive the pass unchanged —
  a redactor that mangles the prompt describing it is a documented trap here.

- **`test_gate_exit_code_end_to_end` tested nothing.** It was
  `"return 2" in inspect.getsource(cmd_pair)` — a source-text grep wearing an
  end-to-end name. Falsified by neutering the gate to `if False and args.gate`
  while leaving the literal in place: the old test passed green on a completely
  disabled gate. It now spawns the real CLI against a stubbed backend and
  asserts actual exit codes — 2 on DO NOT USE, on an unparseable verdict, and on
  an APPROVE carrying a `[CRITICAL]`; 0 without `--gate`; and 1, distinctly, on
  backend failure so CI can tell rejection from unavailability. The replacement
  fails 4 checks against that same broken gate.

- **The gate failed OPEN on conflicting verdicts** — found by GPT-5.6 Luna
  reviewing the two fixes above, and reproduced before fixing. `parse_verdict()`
  returned the FIRST match, so a review saying `SHIP` and later `DO NOT SHIP` was
  gated on the `SHIP` and passed. Same for `APPROVE` followed by `DO NOT USE`, and
  for a review quoting an example verdict before giving its own. A gate that
  cannot tell which verdict is meant must refuse, exactly as it already did for an
  unparseable one: `gate_failed()` now collects every distinct verdict token and
  blocks when there is more than one, naming them in the reason. An identical
  verdict restated is not a conflict — that would be a nuisance failure that
  teaches people to drop `--gate`.

Tests: 64 → 66 (305 → 344 checks).

## 1.1.14 — 2026-08-30

Found by deploying to three Windows boxes and refusing to accept a green number.

- **The drift pin silently degraded to its weak fallback on every install.**
  `_canonical_skill_path()` looked only in a hardcoded `~/.hermes`, so on any
  Windows box — where the home is `%LOCALAPPDATA%\hermes` — it never found the
  skill sitting right next to it and fell through to "canonical SKILL.md not
  found, template shape checked alone". The estate reported 288 checks against
  305 on the mac: 17 checks were skipped, and the one guarding the two-copy
  contract was among them. It now honours `HERMES_HOME`, `LOCALAPPDATA`, and
  derives the home from devpair.py's own location.

## 1.1.13 — 2026-08-29

Documentation catch-up. 1.1.12 added the `verify` mode to the CLI and the SKILL,
but the README was never updated: it still said "the five modes" and its
chat-phrase table had no `verify` row, so the operator-facing doc did not admit
the mode existed.

- README documents `verify` — what it is for, how it differs from `review`, the
  four verdicts, and that its template is pinned to the canonical verify-results
  skill.
- `check_consistency.py` now cross-checks any "the N modes" claim in SKILL.md or
  README.md against the mode tuple in the source, so a mode added without a doc
  update fails the gate. Verified by reverting the README and watching it fail.

 2026-08-29

Reviewed by GPT-5.6 Luna (verdict: NEEDS WORK). It ran live probes rather than
reading, and was right on every material point.

- **BLOCKER, self-inflicted in 1.1.11: the verdict parser could not read the
  heading the template mandates.** `## PASS 6 — VERDICT & WHAT HAPPENS NEXT`
  parsed as `None`, so every verify run stored no verdict and `--gate` failed
  closed on a clean `APPROVE`. Found while checking one of Luna's claims, not
  reported by it. The regex now accepts trailing words in the heading.
- **The 1.1.11 drift pin was theatre.** It compared `SHAPES["verify"]` against
  hardcoded strings and never opened verify-results/SKILL.md — editing the
  canonical skill passed green. It now loads the real file (repo sibling, then
  the install), compares pass numbering and titles, checks the normative clauses
  exist on both sides, and asserts every verdict the skill defines is one the
  gate can parse. Verified by Luna's own falsification: renaming PASS 5 in the
  skill alone now fails.
- Stale "five passes" comments corrected in the source and CLI epilog.
- Tests 63 → 64 (305 checks).

## 1.1.12 — 2026-08-29

Reviewed by GPT-5.6 Luna (verdict: NEEDS WORK). It ran live probes rather than
reading, and was right on every material point.

- **BLOCKER, self-inflicted in 1.1.11: the verdict parser could not read the
  heading the template mandates.** `## PASS 6 — VERDICT & WHAT HAPPENS NEXT`
  parsed as `None`, so every verify run stored no verdict and `--gate` failed
  closed on a clean `APPROVE`. Found while checking one of Luna's claims, not
  reported by it. The regex now accepts trailing words in the heading.
- **The 1.1.11 drift pin was theatre.** It compared `SHAPES["verify"]` against
  hardcoded strings and never opened verify-results/SKILL.md — editing the
  canonical skill passed green. It now loads the real file (repo sibling, then
  the install), compares pass numbering and titles, checks the normative clauses
  exist on both sides, and asserts every verdict the skill defines is one the
  gate can parse. Verified by Luna's own falsification: renaming PASS 5 in the
  skill alone now fails.
- Stale "five passes" comments corrected in the source and CLI epilog.
- Tests 63 → 64 (305 checks).

## 1.1.11 — 2026-08-29

The `verify` template had drifted from the verify-results skill it implements —
caught by GLM-5.3 reviewing the skill, not by any check here.

- **Template realigned to six passes.** `CHECKS THAT WOULD SETTLE THIS` is now
  PASS 5 and the verdict is PASS 6, matching verify-results 0.0.1. The two files
  are one contract in two copies; nothing mechanical was stopping them diverging.
- **New EVIDENCE BASIS section**, demanded before PASS 1: name the artefact
  (path, line count, SHA), quote command output verbatim, and cap the verdict at
  REVISE BEFORE USE when only part of the work was seen. An APPROVE on a partial
  view launders a guess as an assurance.
- **PASS 2 no longer double-counts.** A defect found there also belongs in PASS 1
  where it carries a severity; PASS 2 records check status only.
- **PASS 4 no longer pads to a count** — "up to five, or None".
- New test `test_verify_template_matches_the_verify_results_skill` pins all of
  the above so the drift cannot recur silently. 62 → 63 tests (294 checks).

## 1.1.10 — 2026-08-29

New `verify` mode, so a *verification* pass can be routed to a different model —
the same independence argument as code review, applied to any finished work.

- **`devpair verify`** runs the five-pass post-hoc critique of the `verify-results`
  skill (errors, hallucination check, gaps, ranked improvements, verdict) against
  work that already exists. Code is the primary case — a diff, a PR, a script, a
  config, a migration, a test suite — but it is deliberately domain-agnostic and
  works equally on a document, an analysis, or a plain answer. It carries its own
  role so it is not told it is reviewing software when it is not.
- **Label vocabulary is verify-results', not devpair's** — `[VERIFIED ERROR]`,
  `[UNSUPPORTED CLAIM]`, `[LIKELY ISSUE]`, `[ASSUMPTION]`, `[STYLE/CLARITY]`,
  `[SAFETY/COMPLIANCE]`. Those labels are shared with `quality-guard`, so
  substituting devpair's own `[BLOCKER]` would make the output illegible to it.
- **Gating understands the new vocabulary.** `DO NOT USE` and `REVISE BEFORE USE`
  join the blocking verdicts, and `count_blockers()` now counts `[CRITICAL]` as
  well as `[BLOCKER]` — otherwise a review full of critical findings passed the
  gate.
- **New section: CHECKS THAT WOULD SETTLE THIS.** The reviewer is toolless, so it
  is asked to name the commands and sources that would confirm or refute its own
  findings. This is what makes two-model verification reconcilable: you do not
  arbitrate between opinions, you run the check.
- **Verdict parsing made tolerant** (found by Kimi K3). It required `#` heading
  hashes and end-of-line, so `PASS 5 — VERDICT` without hashes, or an inline
  `VERDICT: APPROVE`, parsed as None. That does not fail safe — unparseable fails
  the gate, so well-formed reviews were being rejected on punctuation. Now accepts
  both, while still rejecting prose that merely mentions the word.
- Tests: 58 → 62 (287 checks). Verified end-to-end against a planted deliverable:
  `devpair verify --gate` returned `DO NOT USE`, exit 2, all five passes plus a
  populated CHECKS section, catching a fabricated statistic and a dosing ambiguity.

## 1.1.9 — 2026-08-29

- Docs/installer follow-up: both READMEs were left at 1.1.8 by the version bump,
  and the install section was POSIX-only despite this being the Windows release
  — it now shows the PowerShell one-liner (verified on a real Windows host) and
  describes the `.cmd` shim and `%LOCALAPPDATA%\hermes` home. Repo now ships
  `skills.json`, so a remote `--list` no longer prints a 404 on a first-time
  install; optional fetches are quiet.

Windows installability. Found while installing onto a Windows host: the skill
installed but was invisible to every Hermes surface, and its own install gate
failed 2 of 243 checks.

- **`platforms:` said `[macos, linux]`.** Hermes filters skills against that
  frontmatter list at seven call sites (`skill_matches_platform`), so on
  Windows the skill installed but never appeared in the available-skills
  list — despite 1.1.7 shipping first-class Windows support (`msvcrt`
  locking, `.cmd` shim, `%LOCALAPPDATA%\hermes` home resolution). Now
  `[macos, linux, windows]`.
- **The unreadable-ledger tests were POSIX-only.** They simulated an
  unreadable ledger with `chmod 0o222`, but on Windows chmod's read-only bit
  blocks writes, never reads — the ledger stayed readable and both checks
  failed (the production refusal itself was never exercised). On Windows the
  test now simulates the same seam production code depends on (`read_text`
  raising `OSError`); POSIX keeps the real chmod. All checks pass on Windows.


## 1.1.8 — 2026-08-29

Second round of the same Luna review. It accepted the 1.1.7 fixes and the
uncapped-permissive asymmetry, then named three things that still stopped the
cap being *reliably* hard. Two were real; the third was a fair challenge to the
test, not the code.

- **Unreadable is not zero.** `_scan_ledger()` turned any read `OSError` into
  `([], 0)`, so a ledger that was appendable but not readable (write-only perms,
  ownership damage) reported zero usage and reopened an already-spent cap.
  Reproduced: cap 1, one run logged, `chmod 222` — the next run was allowed. The
  scanner now returns a third value, `readable`, and distinguishes *no ledger
  yet* (a genuine zero) from *cannot read it* (unknown). Enforcement refuses on
  unknown.
- **A cap that cannot lock is not a hard cap.** Previously an unavailable
  `flock`/`msvcrt` degraded to a stderr warning and carried on, which is exactly
  the "advertised guarantee we cannot keep" this layer exists to avoid. With a
  cap set and no lock available, devpair now refuses; `allow_unlocked_cap: true`
  opts in to an advisory cap deliberately. The refusal names NFS/SMB explicitly,
  since a network filesystem can report a lock while not excluding other hosts —
  the residual failure mode Luna correctly said cannot be detected after the
  fact.
- **The race test proved the wrong thing.** It was thread-only, sharing one
  interpreter. Added a real multi-process test: four separate Python
  interpreters, timed to collide on the same ledger, against `daily_cap: 1` —
  exactly one is allowed and exactly one entry is written.
- Luna's stale-lock concern was investigated and dismissed on its own advice:
  POSIX `flock` releases on descriptor close, including process death, so a
  leftover lock *file* is harmless.
- Tests: 55 → 58 (243 checks).

## 1.1.7 — 2026-08-29

Hardening the 1.1.6 cap after a cross-model review by `openai-codex/gpt-5.6-luna`
found it was advisory in four separate ways. Every finding was reproduced with a
live falsification harness before being fixed, and each now has a regression test.

- **The cap was raceable.** `authorize()` did check-then-append with no lock, so
  two processes both read `used < cap`, both appended, and both called a
  backend. Reproduced: four concurrent runs against `daily_cap: 1` produced four
  `ALLOWED` and four ledger entries. Count and append now happen under one
  exclusive file lock (`flock`, `msvcrt` on Windows); the same repro now yields
  exactly one allowed run and one ledger entry. Where no locking primitive
  exists the cap degrades to advisory **and says so on stderr** rather than
  quietly offering a guarantee it cannot keep.
- **A ledger write failure silently permitted the paid call.** With the ledger
  path unwritable the run proceeded unrecorded, which also made the cap
  permanently uncountable (`runs_today()` stuck at 0). `log_invocation()` now
  reports success, and when a cap or `require_attestation` is in force an
  unrecordable run is refused. With nothing being enforced the ledger stays
  best-effort — an audit trail should never block a review nobody limited.
- **A corrupt line undercounted the quota.** Unreadable lines were skipped
  silently, so a torn write let runs continue past the cap forever. `_scan_ledger()`
  now returns a corruption count, and enforcement refuses on an unprovable
  total: an unprovable limit is not a limit. `devpair audit` stays lenient, so a
  human can still read the surviving history.
- **A torn line ate the next record too** (found while verifying the above, not
  in the review). A crashed writer leaves a line with no trailing newline, and
  the next append concatenated onto it, destroying *both* records. Appends now
  heal the missing newline first, and are `fsync`ed.
- **Valid JSON of the wrong type bricked the whole CLI.** `config.json`
  containing `[]` (or a string, number, or `null`) crashed `_load_cfg()`
  consumers with `AttributeError` — and because `_load_roster()` runs before
  argparse, even `devpair --help` died. Wider than reported: Luna named only
  `daily_cap()`. Non-object configs are now ignored with a clear stderr note.
- Tests: 50 → 55 (228 checks), including a threaded four-way race on the cap.

## 1.1.6 — 2026-08-29

Enforcement. 1.1.5 declared the skill "USER-INVOKED ONLY" and then admitted, in
its own docs, that nothing enforced it — an agent that ignored the paragraph
faced no obstacle. This release replaces most of that admission with mechanism.

- **Invocation ledger.** Every paid run appends to `<hermes-home>/devpair/
  invocations.jsonl` *before* the backend is called: timestamp, mode, reviewer,
  driver, who asked, context size, cwd, pid. Written before rather than after so
  a run that crashes mid-review is still on the record. A corrupt line is
  skipped, never fatal — losing the audit trail must not take the tool down.
- **`devpair audit`** reads it back: `--days N`, `--json`. It explicitly counts
  and flags runs that named nobody as the requester, which is exactly where an
  agent self-initiating would show up. Free to run.
- **`daily_cap` — the part an agent cannot argue with.** A hard ceiling on paid
  runs per day in `config.json`. Past it the process exits without calling any
  backend, regardless of what the caller believes it was authorised to do.
  Measured at 0.08s to refuse, versus a full review's tokens. `0` (default) is
  unlimited; a malformed value falls back to unlimited rather than bricking.
- **`--requested-by WHO`** (env: `DEVPAIR_REQUESTED_BY`) records who asked.
  Optional by default and recorded as `unattributed` when absent;
  `require_attestation: true` makes it mandatory. Documented honestly as an
  attestation a lying caller can forge — a record, not a lock. The cap is the
  lock.
- `--dry-run` stays genuinely free: it is gated before the authorize() call, so
  it never writes a ledger entry or consumes cap. It now also reports cap usage,
  making it a real preflight.
- Docs: SKILL.md and README.md gain an *Accountability* section stating plainly
  which of the three mechanisms an agent can evade and which it cannot. The
  README's "Two ways to use it" is renamed *Using it* — it had grown to four
  subsections; numbering corrected.
- Tests: 44 → 50 (211 checks). The new ones pin that the cap refuses *before*
  `run_reviewer`, that a refused run burns no ledger slot, that `--dry-run`
  spends nothing, and that the test harness redirects the ledger so running the
  suite cannot pollute a real audit trail.

## 1.1.5 — 2026-08-28

Invocation policy and reviewer choice — both driven by how the tool actually
costs money in practice.

- **`--with` and `--reviewer` together now refuse instead of silently picking
  one.** Passing both made `--with` win and discarded `--reviewer` without a
  word, so a user who named two reviewers watched a model they had not chosen
  answer the review. The tool now exits naming both flags. (Found reviewing the
  1.1.5 release itself: the flag-conflict case was exactly the "what the tests
  do not prove" gap called out in that review, and it was real.)

- **The skill is now USER-INVOKED ONLY.** Previous versions instructed agents to
  call devpair "proactively, without being asked", which spends a second model's
  tokens on every non-trivial change — including small ones where the review is
  worth nothing. The skill now states plainly: never self-initiate; if a review
  looks warranted, *offer it in one sentence and stop*. The trigger table that
  read as a standing instruction has been replaced with a mode-selection table
  used only once the user has asked.
- **`--with PROVIDER/MODEL` lets the user name the pair directly.** It does not
  need to be in the roster, and it outranks roster order. Same-family choices
  (a Claude driver reviewed by Claude) warn but proceed — an explicit
  instruction is the user's call, not the tool's. A bare model name resolves its
  provider from the roster when possible, and refuses with the correct form when
  not.
- `followup` is documented as another paid call — offer it, don't fire it
  automatically.
- Cost guidance added: prefer `--files` over a wide `--diff`, and `--dry-run`
  shows the reviewer and context size for free.
- **Documentation pass.** New README section *"Two ways to use it"* covering
  invocation from a Hermes conversation (plain English — there is no slash
  command and no `hermes devpair` subcommand), the manual-only policy, and
  running the CLI yourself; plus *"Selecting the reviewer model"* documenting
  the three precedence levels (`--with` > `--reviewer` > roster `order`) in both
  chat and CLI form. `--driver` is now correctly labelled as an agent's
  responsibility, not something a chat user types.
- Doc consistency fixes found by audit: SKILL.md still advertised 32 tests/125
  checks and told users to hand-edit the `REVIEWERS` dict (superseded by
  `config.json`, which survives upgrades); the README hardcoded
  `~/.hermes/devpair/sessions` despite 1.1.4 making the home portable; the live
  the controller box SKILL.md was stamped 1.1.5 while still carrying the removed
  "call proactively" text. `.pytest_cache/` added to `.gitignore`.
- **Post-release review by GPT-5.6 Luna (the tool reviewing itself) found three
  more defects, all reproduced before fixing:**
  - `_load_roster()` inferred a family with an `or` chain, but `_family_of()`
    returns the *string* `"unknown"`, which is truthy — so a roster entry like
    `{model: my-fast-coder, provider: anthropic}` with no declared `family`
    stayed `"unknown"` and was offered to a Claude driver as independent. This
    is the same bug class fixed for the driver path in 1.1.3, through a third
    door. Added `_resolve_family(model, provider)`, used by both the roster
    loader and `--with`.
  - `--with` on a target whose model *and* provider are both unrecognised was
    silently presented as independent. It now carries an `unverifiable` flag and
    warns that independence cannot be established, while still proceeding —
    an explicit user instruction is honoured, but never dressed up as a
    guarantee.
  - Docs: a stale check count, an unmatched trailing quote that made the
    `--with` example uncopyable, and a hardcoded `~/.hermes` that contradicted
    1.1.4's portable-home work.
- **`USER-INVOKED ONLY` is now labelled honestly.** Luna's strongest point: it
  is a behavioural instruction, not a technical guarantee — the CLI cannot tell
  a user-approved call from an agent-initiated one. SKILL.md and README now say
  so explicitly and point at the tool-approval layer for a hard gate. Conceded
  rather than papered over.
- **The `unverifiable` fix only covered one of three paths (found by Opus 5 in
  followup).** 1.1.5 flagged an unprovable reviewer on the `--with` path only.
  Automatic selection and `--reviewer` still presented an opaque roster entry as
  independent — and that was the *dangerous* direction, because automatic
  selection is the default and needs no user typo to trigger. An unknown family
  compares as "different" against every driver, so `{model: opaque-model-x,
  provider: mystery-gw}` was silently auto-picked as the proven-independent
  reviewer. Now:
  - `unverifiable` is set on all three selection paths.
  - Proven-independent reviewers sort ahead of unprovable ones, which remain
    available as fallbacks rather than being dropped.
  - `same_family_as_driver` no longer treats `unknown == unknown` as a family
    match, which had misrouted an unknown driver + unknown reviewer into the
    wrong warning.
  - The independence state is printed in the human footer *after* the review
    (where it is actually read) and exposed as `independence` in `--json`, both
    keyed off the reviewer that actually answered — backend fallthrough could
    otherwise report the first choice's independence for a different model.
- Tests: 41 → 44 (175 checks), all passing. The three new tests were confirmed
  to fail against the pre-fix code before the fix was applied.

## 1.1.4 — 2026-08-28

Portability + installer. Until now the tool only ran correctly on the machine
it was written on.

- **State no longer assumes `~/.hermes`.** `_resolve_hermes_home()` checks
  `HERMES_HOME`, then `%LOCALAPPDATA%\hermes` (the real layout on Windows —
  verified on a live box where the home is
  `C:\Users\<user>\AppData\Local\hermes`), then `~/.hermes`, then any dotted
  directory that actually *looks* like a Hermes home. Copying the old build to
  a Windows machine would have written sessions into a directory the agent
  never reads, silently. `config.yaml` is resolved the same way.
- **`--cmd` uses the platform's shell.** `bash -lc` on POSIX, `cmd /c` on
  Windows, which has no bash.
- **The reviewer roster is machine-local.** `config.json` may declare
  `reviewers`, which REPLACES the shipped defaults; families are inferred from
  model or provider when not stated, and malformed entries are dropped rather
  than trusted. A roster copied between machines named providers that did not
  exist locally.
- **Repo-root `install.py` installs any skill** from a `skill.json` manifest:
  detects the Hermes home, installs `SKILL.md`, installs declared code files,
  writes a platform-correct CLI shim (`.cmd` on Windows, interpreter-chain
  bash script on POSIX), generates a starter roster from that machine's own
  configured providers, then runs the skill's test suite as the install gate
  and reports honestly if it fails. `--dry-run` and `--list` supported.
- One-line install (no clone needed):
  `curl -fsSL <raw>/install.py | python3 - dev-pair`
- Tests: 32 → 35 (137 checks), all passing. New: HERMES_HOME resolution,
  machine-local roster, malformed-roster fallback.

## 1.1.3 — 2026-08-28

Security and correctness pass, from an independent cross-model review
(Claude reviewing Kimi's implementation — the tool's own premise applied to
itself). All four findings were reproduced with live tests before fixing.

- **[BLOCKER] Secrets are no longer sent to third-party model APIs.** `gather()`
  previously posted the working tree verbatim: a repo containing an OpenAI key,
  a Postgres URL with a password, and a GitHub token leaked all three into the
  outbound prompt with no warning. Added `redact_secrets()` with 13 credential
  patterns (vendor token shapes, JWTs, private-key blocks, URL passwords,
  secret-looking assignments, auth headers), applied at a single chokepoint on
  `gather()`'s return so no future context source can bypass it. Only the secret
  itself is replaced — key names, URL hosts and header names survive so the
  reviewer can still reason about the code. Obvious placeholders
  (`<your-key-here>`, `changeme`) are deliberately left intact. The user is told
  how many values were redacted.
- **[BLOCKER] The same-family guard now fails CLOSED.** `_family_of()` returned
  `"unknown"` for any model name outside six hardcoded regexes, and `unknown`
  never equals a reviewer's family — so every reviewer was offered as
  "independent". A driver aliased as `my-custom-alias` on `anthropic` was
  offered Claude as an independent reviewer. Now: family is inferred from the
  **provider** when the model name is opaque, and if it is still unidentifiable
  the tool refuses with instructions rather than faking the guarantee.
- **[MAJOR] Untracked files are read, not just named.** `git diff` cannot show
  new files, so a review of new-file-only work saw a filename and nothing else —
  and reported a misleading "no diff found". Untracked files are now included as
  line-numbered code (max 5 files, 8k chars each, 256KB per-file cap, binaries
  and empties skipped), and the false "no diff" note is suppressed when new
  code is present.
- **[MAJOR] A missing `hermes` binary no longer crashes the run.** `run_reviewer`
  caught only `TimeoutExpired`, so `FileNotFoundError` escaped the retry loop and
  killed the process with a traceback. Now a soft failure that falls through to
  the next backend and names the cause.
- `pick_reviewer()` accepts an explicit driver spec (it previously ignored
  `--driver` entirely), and `doctor` gained `--driver` so its same-family column
  reflects the live session rather than the config default.

### Also in 1.1.3 — the deferred feature set

- **`--gate` makes a verdict machine-actionable.** Exits **2** (distinct from 1,
  a backend failure) when the verdict is `DO NOT SHIP` / `NEEDS WORK` / `STOP` /
  `RECONSIDER`, when any `[BLOCKER]` is present even under a good verdict, or
  when the verdict cannot be parsed at all — a gate that can't read the answer
  must not report success. Off by default: devpair stays advisory unless asked.
- **The reviewer's `file:line` claims are now verified.** It reasons from pasted
  text and cannot open files, so every cited anchor is checked against the real
  tree; missing files and past-EOF line numbers are listed under
  `UNVERIFIED CLAIMS` and stored on the session turn. The docs warned about
  hallucinated anchors and then did nothing — now the warning is enforced.
- **`doctor` probes backends in parallel.** Serially this was up to 4 × 300s of
  dead waiting; now one `ThreadPoolExecutor` pass.
- **`--budget N` caps total wall-clock across the whole fallthrough.** Without
  it, three dead candidates at the 420s default meant a 21-minute wait before
  learning nothing worked. Each attempt's timeout is clamped to what remains,
  and the run reports how many backends went untried.
- **Token accounting per turn.** Input/output estimates are shown in the footer
  and stored on the session turn (`tokens_in_est`, `tokens_out_est`) alongside
  the parsed verdict and blocker count — the data needed to tune reviewer order
  for a tool whose every turn is a paid API call.
- **`devpair prune [--days N] [--dry-run]`** for session housekeeping. The
  active session is never deleted regardless of age.
- Tests: 18 → 32 (125 individual checks), all passing. New: secret-leak
  end-to-end, redactor unit cases, fail-closed on unknown family, provider-based
  family inference, `pick_reviewer` driver honouring, untracked-file visibility,
  missing-binary soft failure, verdict parsing/gating, claim verification,
  parallel doctor, wall-clock budget, token estimates, prune semantics.

## 1.1.2 — 2026-08-28

Documentation release.

- Added `README.md`: human-facing documentation covering what the tool is and
  why it exists (cross-model supervision), the architecture, installation and
  configuration, per-mode usage with examples, the output contract, the safety
  model, and a troubleshooting table. SKILL.md remains the agent-facing
  contract; README.md is the operator-facing guide.
- No functional change.

## 1.1.1 — 2026-08-28

Initial public release (first publication to the hermes_skills repo).

- Published copies sanitized for public consumption: provider IDs in the
  shipped `REVIEWERS` roster genericized (edit them to match your own Hermes
  `config.yaml`), machine-specific operational notes removed from SKILL.md,
  wrapper interpreter list made generic.
- No functional change vs 1.1.0.

## 1.1.0 — 2026-08-28

Correctness hardening after self-review of the tool's own guarantees.

- **Driver identity:** added `--driver [PROVIDER/]MODEL` flag and
  `DEVPAIR_DRIVER_MODEL`/`DEVPAIR_DRIVER_PROVIDER` precedence over the
  `config.yaml` default. The same-family guard previously trusted the config
  default, which is wrong in any session running a model override — the tool
  could silently pick the driver's own family as the "independent" reviewer.
- **Wrapper:** the CLI wrapper now smoke-tests an interpreter chain instead of
  hard-depending on a single venv path (a transiently broken venv had killed
  the tool with getpath/init_fs_encoding errors).
- **followup** on a session with no earlier turns now warns on stderr instead
  of silently behaving like a fresh critique.
- **Session saves are atomic** (tmp + os.replace) and a concurrent run now
  merges into the pinned session instead of orphaning a same-timestamp file.
- **`--diff-ref` uses merge-base semantics** (`REF...HEAD`) so branch reviews
  show this branch's changes, not the ref's drift; uncommitted work is
  appended as a separate labelled section.
- **Fixed phantom context command:** the argparse subparser dest (`cmd`)
  collided with the `--cmd/-c` option, so every run without `-c` executed a
  stray `bash -lc pair` and injected its failure into the review prompt.
  Renamed the dest to `subcmd`.
- **doctor** gives slow local reasoning models a 300s probe timeout instead of
  failing a working-but-slow backend at 90s.
- Tests: 12 → 18, all passing (new: driver precedence, same-family guard with
  explicit driver, empty-followup warning, atomic saves, merge-base diff,
  phantom-cmd regression).

## 1.0.0 — 2026-08-26

Initial build.

- Five pairing modes (critique, review, debug, alt, followup) plus log, reset,
  doctor, and --dry-run.
- Reviewer subprocess is read-only by construction (`hermes -z ... -t ""`).
- Same-family reviewer refusal with explicit skip reasons; `--reviewer` as the
  deliberate override; full independent-candidate fallthrough on backend
  failure.
- Session memory (`sessions/*.json`) so followup notices silently dropped
  concerns and concedes when out-argued.
- Forced output shapes per mode; findings ranked BLOCKER/MAJOR/MINOR with
  file:line.
- 12 regression tests covering selection, refusal, side-effects, error
  propagation, and truncation maths.
