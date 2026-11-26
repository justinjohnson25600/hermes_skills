# Executor handoff — delegating the build to a named coding model

When the user names a model to do the coding, the hand-off becomes executor runs:
one self-contained prompt file per phase, orchestrator verification between phases.

## Route selection and proof

- Try the named executor's own CLI first. On auth failure (expired OAuth, refresh
  refused), switch to the Hermes-managed provider route — never block on re-login
  the user must perform:

  `hermes chat --query-file PROMPT.md --oneshot --in REPO -m MODEL --provider PROVIDER --reasoning LEVEL`

- Pin the provider explicitly whenever the model name is served by more than one
  configured provider; unpinned names have landed on the wrong backend with a
  plausible-looking answer.
- Pass only the flags shown above. A custom `--source` tag is rejected with
  `invalid_params` before any model call: the run exits 1 with zero commits and
  looks like an executor failure. Take the session id from the `Session:` line at
  the end of the run's log instead of tagging the run.
- Prove the route before the first real phase: run a one-line probe prompt, read
  the probe's session record back, and confirm the recorded model AND provider
  fields (gateway base URL if present). Record the evidence in the brief.
- Reading the probe's session back: `hermes sessions list --limit 3` shows the
  probe's id, then `hermes sessions export <id>` writes a JSONL file into the
  current directory — parse it line-wise (one JSON object per line, NOT one JSON
  document), find the object with matching id, check its `model` and
  `model_config.gateway_runtime.provider`, then delete the export file.
  Deterministic per-run audit instead of the export: query the profile's session
  store read-only (sqlite on `state.db` with a `?mode=ro` URI): the session row's
  `model` and `billing_provider`, plus its `session_model_usage` rows for
  per-model call counts. Per-model counts are the point — they expose a fallback
  to another model that the run's own transcript and banner hide.
  When the host's lifecycle guard refuses a terminal command that names the
  session database, do not rephrase the command to get past it: use
  `hermes sessions export --session-id <id> --format jsonl <file>` instead. It
  gives the session's `model`, `billing_provider` and `api_call_count` but no
  per-model rows, so report the audit as session-level only.
- A session record can contradict itself: the `model` field names a fallback
  model while `billing_provider` names the requested provider, even though the
  launch pinned both. Do not conclude identity from one field, and do not spend
  a paid review call on that run's output while the contradiction stands —
  record the run as route-unverified, re-establish identity from per-model
  usage rows or a fresh probe, and say so to the user in the meantime.

## Phase prompt anatomy (self-contained — the model sees nothing else)

Context you hold but never write down is context the model invents around: baselines, prohibited
files, exact commit lists and the VERIFICATION contract go INTO the prompt.

- **Ground truth**: measured suite baselines with exact commands and interpreter
  paths. Interpreters differ per repo; run the baseline yourself, never assume
  the default `python3` is the one the suite passes on.
- **Prohibitions**: foreign in-flight files named explicitly, read-only allowed,
  never edit/stash/revert/commit. State any ONE mechanical exception (e.g. a
  one-line `from __future__ import annotations` in a foreign untracked file) and
  forbid committing it.
- **Gates**: when a file is shared with a concurrent session, the FIRST step is a
  porcelain status check of that file with an exact skip line and a hard stop.
- **Tasks**: numbered; cite file:line but mark line numbers drift-prone — locate
  by the quoted code. Behavioural changes are TDD with falsification: the test
  must be shown red before the fix and green after, evidence in the report.
- **Commit plan**: exact file-scoped `git add` lists per commit, never whole-tree
  adds; post-commit `git show --stat HEAD` must be checked to prove no foreign
  file entered.
- **Report contract**: end with a `VERIFICATION:` block of command+result lines;
  a task that fails 3 genuine attempts becomes `BLOCKED-<task>: <reason>` and the
  run continues with the rest.

## Orchestration

- One executor run per phase. Between phases, verify INDEPENDENTLY: re-run the
  suites, re-run the diff audit, re-run the guard — never sign off from the
  run's own summary; a completed run is a self-report, and its stat lines can
  quietly misname a file (underscores eaten by transcript rendering) or overstate
  what landed. Self-reported VERIFICATION blocks are claims to check, not evidence.
- Open the source before writing a fact into a prompt or report as verified: check the field is
  populated AND matches memory, and read profile-specific facts (cron times, job ids) from that
  profile's own files, never from memory.
- Audit each run's session for model identity yourself (sqlite audit above): any
  model row other than the named executor means the route fell back — treat the
  whole run's output as suspect, not just the parts that look off.
- Re-verify each claim on EVERY pinned interpreter: a suite green on the venv
  Python can fail on the system Python the schedule actually runs; the phase is
  not done until both are green.
- Prove the run happened before recording it done: new commits beyond the base,
  clean worktree, log file in place. A completion notification can be re-delivered
  for a process already replaced by a relaunch — its exit code describes the old
  process, and against a base-anchored worktree it reports success on work that
  never started.
- Include an adversarial data probe between phases for any scrub/redaction or
  outbound-packet code: place the real identifiers (roster notes, ids, serials)
  into free-text fields, render the packet, and grep the output for raw values
  before accepting the phase.
- Write every allowlist entry in a masking or redaction specification as the artefact it spares
  ("date strings", "git commit hashes"), never a bare shape class ("a number", "a hex string of
  7–64 characters"): the executor implements the stated shape faithfully, and a shape class
  passes every test written from it while letting identifiers (chat ids, machine ids) straight
  through. Falsify outbound-scrub code with the REAL identifiers placed in free text and a grep
  of the rendered output before trusting its synthetic suite — fixtures built from the same
  shape classes pass on exactly those shapes.
- Fix rounds after a review: reproduce each finding yourself first (the
  reviewer's "what I'd test first" is usually a ready-made reproduction) and
  write the observed result into the fix prompt, with the required behaviour and
  the tests that must go red then green. A finding passed on unreproduced invites
  a fix for the wrong defect.
- Reproduce a reviewer's falsifier through the executor's OWN test harness —
  subclass its Base/gap fixtures and drive the real entry points — instead of
  rebuilding fixtures by hand: you inherit the real ingestion paths, seeded
  clocks and assertion helpers for free, and the reproduction converts into the
  regression test the fix round must adopt.
- When your reproduction of a reviewer's falsifier FAILS against the fixed
  code, read the fix's own tests before declaring a defect: the intended end
  state may differ from your assertion (a recovered rejection landing late
  correctly decides the claim REJECTED, not still-claimed), and the
  misprediction is yours — the shipped tests' names usually state the intent.
- When a fix changes WHERE something runs (an isolated clone, another
  interpreter, another host), prove that premise yourself before prompting it:
  one manual run of the existing suite in the new place costs minutes, a fix
  round built on a false premise costs the round.
- Carry every reviewer finding CLASS into all later phase prompts, not just the
  phase it was found in: a hostile-input crash found in one phase (an integer
  too large for a float check) reappears verbatim in the next phase's validator
  when the later prompt names only its own defects. Keep one running list of
  classes and paste it into each new prompt as required tests.
- When the same class comes back in a second review round, stop closing one
  more instance and change the design so the class cannot occur (a signal
  handler that never raises instead of protecting one more statement pair; one
  catch-all per record instead of one more exception type). Say so in the fix
  prompt, or the executor patches the cited line again.
- A reviewer can find NEW failure paths inside the mechanism your fix added,
  even when the original finding is resolved: after reproducing, treat the
  fix's own design as the suspect and write the fix prompt as a design change
  ("this is a design change, not three patches"), naming the new failure paths
  explicitly as required RED tests.
- A gap/hold mechanism that a failure can erase (a marker row deleted when the
  file goes away, a newer snapshot clearing an older hold) is one design with
  one shape: keep the held state in two independent stores (a DB row plus the
  exact bytes spooled aside) AND derive it from present-but-unmarked sources at
  decision time; clear it only when the exact bytes land or by an audited
  dismissal that can only ever make the held claims UNKNOWN, never verified;
  bound what it holds to claims recorded before the held evidence could have
  started; and when neither store can be written, skip the whole decision step
  for that run and exit non-zero so the failure route alerts. Three clear-path
  rules close the design: every clear matches the hold's FULL identity
  (source key AND content hash — a same-key replacement with different bytes
  must never delete a guard for the old bytes); a store that cannot be read
  (a directory listing denied) becomes an UNKNOWN hold covering everything it
  might contain, never "empty"; and a dismissal that could not turn every held
  claim unknown rolls back whole, closing nothing.
- Wall-clock order is not evidence after recovery: "created after the restart
  began" cannot prove "never activated" across a clock step-back or a lost
  history. A recovery window protects by elapsed-since-restart, not by comparing
  timestamps written on different sides of a clock jump. Test with an injected
  clock: swapping `time.time` in-process reproduces a backwards step without
  touching the system clock.
- When a review budget caps out with one finding still open, do NOT merge on
  your own checks and do NOT spend a fourth call without a grant: implement and
  verify the fix, stage the scoped review packet, and put the merge question to
  the user ("one more scoped call, or merge on my verification") — the grants
  that authorized extra rounds usually name specific phases, and assuming yours
  is covered re-opens a budget line.
- A reviewer's "what I would test first" falsifier is often the test to REQUIRE
  in the fix round: one prompt line turning it into a named regression test ("a
  child started from the old tree survives activate, clock-step, restart,
  prune, then imports from it") converts the next round's finding into this
  round's green evidence.
- A review round may RESOLVE an old finding by acknowledging the design
  alternative you argued for (start-time vs receipt-time deadlines): record
  those concessions in the triage file — a later round or phase re-litigating
  the same design point cites the triage, not the transcript.
- Carry each phase's review-verdict state (spent calls, remaining budget,
  whether a PASS would merge) in a state file the orchestrator updates after
  every call, before the next prompt is written: prompts for later phases get
  drafted from stale budget numbers when the state file lags, and a stale "2
  calls left" becomes an unauthorized third call.
- A scope sentence written into a review ask is a claim the reviewer will
  test: state what the mechanism does ("released at the first watchdog pass
  after the limit"), never the stronger-sounding summary ("no later than").
- Before a fix prompt tells a guard to FAIL on what it cannot evaluate, prototype
  the rule on the real tree and count the unknowns: an instruction that is red on
  a correct repository costs a whole round and trains readers to ignore the guard.
  Prefer "an unknown widens the search" (treat the unknown as every possibility)
  over "an unknown fails", and measure the false alarms of the widened rule on
  the live tree before prompting it.
- For a static checker, sweep shapes against reality yourself before the paid
  review: generate each variant, RUN it to learn what really happens, and compare
  with the checker's verdict. One sweep of thirty shapes finds the next three
  review rounds' findings in a minute.
- State a checker's promise as a closed list (what is checked, where it looks,
  what is not checked and is only counted). A reviewer tests the sentence; an
  open-ended sentence ("any directory the file can name") is refuted one shape
  per round.
- When a fix changes a mechanism for the whole module (a signal handler that
  stops raising, a lock that moves, an environment that is scrubbed), list every
  place that relied on the old behaviour mechanically (grep or AST, not memory)
  and make the fix prompt demand a structural test with a closed allowlist.
  Timed black-box runs do not find a wait that is normally fast: a helper call
  such as a git query only stalls when the reviewer makes it stall.
- Read the host scheduler's own limits (script time limit, whether it kills the
  process tree) before choosing a wrapper's timeouts: an inner limit above the
  outer one is dead code with a message that can never be printed.
- Measure a scrubber or filter fix on the real corpus with a harness that does
  NOT import the code's own exclusion list: a harness that skips the words the
  scrubber skips is blind to exactly the leak a reviewer will find, and reports
  zero survivors for a defect that is live in the data.
- When a rule is widened to "every typed value", list the schema's keywords
  first (sentinels such as a `local` transport marker or a firmware placeholder):
  they sit in identity fields but name nothing, and mapping them rewrites
  ordinary prose into a false statement about a machine.
- After a fix round, drive the shipped entry points yourself as subprocesses
  with an injected clock (crash before output, broken stdout, unremovable file,
  hostile input) instead of re-reading the author's tests: the author's tests
  share the author's blind spots.
- Phases in disjoint repos may run in parallel; phases sharing a file serialize,
  shared-file phase last, behind its gate.
- Reserve a final orchestrator-executed wrap-up phase (docs, README updates, git
  audits, final sweeps) — verification work needs no coding model.
- Show the user the final prompts (rendered page via the desktop preview pane)
  at or before launch; they approved the route, they can still read the prompts.
- Identity words in a prompt are design decisions: "return the symlink path"
  told the executor to bind a run to a MOVING pointer, and the review found runs
  that mix two releases. When something must be immutable for the life of a run,
  prompt the concrete identity (a content-addressed path, a full sha), never a
  pointer to it.
- A verifier of "the code that runs" must cover what the interpreter actually
  loads, not only the files in the tree: Apple's /usr/bin/python3 reads bytecode
  from ~/Library/Caches/com.apple.python/<absolute path>/, outside any tree, so a
  header-valid divergent .pyc there runs while a manifest check says clean. Run
  pinned code with a fresh, empty PYTHONPYCACHEPREFIX per run, and treat bytecode
  inside a read-only tree as a difference.
- Commissioning a scheduled job is not done until its FAILURE lane is proven:
  run one throwaway job that exits non-zero and read its executions row
  (`failed|delivered`). A job store restored with `failure_deliver: local`
  drops every report that exits non-zero while the success path looks healthy.
- devpair review windows (measured): about 22,800 rendered characters per file
  and 85,500 in total, and rendering adds about 16% to the raw size. Keep each
  attached file under about 19,500 raw characters (split long sources at a
  top-level `def` and label each part with its starting line) and the packet
  under about 73,000, then dry-run until it says `evidence : complete` before
  the paid call. When a rebuilt packet still reads `partial`, cut what
  DUPLICATES the notes before cutting diffs: keep the few test classes that
  encode the reviewed behaviour in full, list the rest by name with their test
  counts, and rebuild the code diffs with zero context lines (hunks only) —
  each cut trades away some of the reviewer's line-citation ability, so record
  in the ask what was trimmed and why.
- Write long prompt bodies with a file tool, not inline in a shell command,
  when the prose names services, gateways or restarts: a host-side command
  guard matches words in the command line and cannot tell prompt text from
  intent, and the blocked path is silent about why. A guard refusal while
  writing a prompt is expected behaviour of the guard, not a blocker — the
  file-tool path is the fix, never a rephrase to slip past the guard.
