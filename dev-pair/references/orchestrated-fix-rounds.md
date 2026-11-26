# Orchestrated fix rounds — driving an executor through a review loop

The counterpart of the followup loop: one model codes, the reviewer critiques,
the driver prompts, verifies and budgets. Triage files, hash-staged packets and
diff-scoped rounds are covered in "Bounding a multi-round panel loop"; this file
is the executor half.

## The executor prompt skeleton

Write one self-contained prompt per round. Sections in order:

1. **Ground truth** — the ONLY writable tree (worktree path + branch + pinned
   HEAD); the production checkout named read-only/never-write; the EXACT
   full-suite command; baselines "measured by the orchestrator at this head"
   with per-interpreter pass counts, known-failing tests named and marked
   leave-alone; interpreter constraints (stdlib only, must work on both, no
   newer syntax); scratch space to use.
2. **Gate** — the first step runs `git status --short` and
   `git rev-parse --short HEAD`; any mismatch prints `GATE-FAILED: <seen>` and
   stops before touching anything. This catches a stale base or dirty tree.
3. **Hard prohibitions** — write scope; no network or remote actions; no
   scheduler/service/plugin/config changes; no model calls or subagents; no
   destructive git (never `git add -A`/`.`/`-a`, no reset/stash/rebase/amend);
   no real hosts, addresses or secrets in tests or docs; never weaken, skip or
   delete an existing test to get green, with a `BLOCKED-<task>: needs <file>
   because <reason>` protocol for out-of-scope files.
4. **Method** — test-first (show RED for the stated reason, then GREEN); every
   guard gets a falsification in a scratch copy; locate code by quoted text,
   never line numbers; three genuine different failures = BLOCKED, continue.
5. **Commit plan** — commit on the phase branch only, explicit paths,
   conventional messages, `git show --stat HEAD` after each to confirm scope.
6. **Report contract** — the final message ends with a `VERIFICATION:` block:
   every check's exact command and literal final line, the red and green lines
   of each falsification, `git log base..HEAD`, an empty `git status`, and every
   BLOCKED line or `BLOCKED: none`.

State each fix item as REQUIRED BEHAVIOUR with your verification status
(reproduced / confirmed by reading / not reproduced — re-examined). Never paste
the review verbatim; distil it, and say which items are closed. For a
rendering or masking fix, give an observed→required table — exact free text
seen at the reviewed head in one column, the bytes it must render in the
other — and require byte-for-byte assertions on those rows plus a seeded
property test when the defect is combinatorial (token joins, nested masks):
generated cases whose rendered output must be exactly one placeholder with no
piece of the source token surviving. Name the only existing assertions the
executor may change — the ones whose expectations were themselves wrong — so a
silent expectation rewrite cannot pass as the fix.

## Between rounds — the orchestrator's procedure

- Reproduce each open finding inertly (scratch fixtures, no production writes)
  BEFORE writing the prompt; mark reproduced vs read-confirmed per item. Vary
  the counterexample's shape while reproducing: prefix and suffix
  contamination, punctuation joins, adjacency to a value the rule exempts —
  a boundary bug is wider than the instance the reviewer reported, and the
  widened observed→required table becomes the fix prompt's rows. Judge every
  output you see against the stated guarantee, not against whether it looks
  harmless: an output you shrugged off in your own run is exactly the finding
  the next review stops on.
- After the executor finishes, re-run the baselines YOURSELF. The VERIFICATION
  block is a claim, not evidence. Diff the tree to see what changed.
- A counterexample reproduced on a scratch fixture is not a verified fix:
  re-drive the scenario through the REAL entry point (the actual CLI/runner
  command, launched the way production launches it) before writing the next
  prompt. The defect class can live in wiring only the real command exercises —
  argument plumbing, env sanitisation, signal delivery, process-tree reaping,
  lock contention, scratch cleanup — none of which a hand-built fixture runs.
- Verify against every caller sharing the changed logic, not only the named
  one. Parameterise the reproduction into a re-runnable harness file (kept
  under scratch, so a later round or a late background notification can
  re-execute it verbatim) and sweep the input shapes the production code
  itself produces — alternative constructors, star-args, computed names,
  env-sourced values — naming the deliberately unsupported forms as
  stated-limits. One confirmed instance proves the reviewer right; the sweep
  finds its siblings before the next paid round does.
- Cover the failure paths deliberately: stall a child via a PATH shim, deliver
  the signal at increasing delays across the process lifecycle, hold the lock
  from an external process, drive hostile values (negative, NaN, overflow,
  wrong type) through every REAL config frontend. Grep the source for each
  frontend first — a knob with no flag/env/config-file cannot be proven
  settable — then write the value through that frontend and read back the
  durable bytes: nothing paused, no partial file left, stale duplicates
  overwritten, exit code as specified.
- Before spending a review round on a guard or checker, run it read-only
  against the LIVE tree it will guard, not only throwaway fixtures: another
  phase's merge can hand it inputs the fixtures never modelled (untracked
  copies of tracked modules under scratch directories), and a scheduled
  consumer turns each false alarm into a recurring page. Expected lines are
  fine; anything else is a finding to fix, never output to tune around.
- Re-check the round's diff against the ORIGINAL guarantee, not the finding
  list: a fix that satisfies the finding can violate the property (e.g. an
  instruction to split candidate strings on separators recreating the leak it
  closed). If your own instruction caused a new defect, say so in the triage.
- Before reading further, grep the executor log for `GATE-FAILED`; a gate
  failure means the round never started on the base you think it did.
- Check inputs the reviewed code consumes against the live tree at read time.
  A roster, config or fixture list travels with the product in the same repo:
  the worktree holds it at the base commit while the live tree's copy moves
  on, so scoring documents (triage, ask, fix notes) generated from the stale
  copy mis-score the round. Read the current copy with
  `git -C <live-checkout> show <main>:<path>` and regenerate the review-facing documents
  from it just before the paid call — code is still read from the worktree, its
  inputs are verified fresh.
  - Extend the evidence run to cover what the round ADDED, not only what existed:
    a round that installs a new script, job or suite leg gets that artefact driven
    through its real invocation inside the same verification run whose numbers go
    into the notes, and the notes' leg list updated to name it — evidence that
    skips the round's own new surface endorses the round without ever exercising
    it.
  - Use the wait on a paid call to prepare the NEXT phase: dispatch a read-only
    inventory subagent (reads and collection-only commands; never writes to the
    repo, its state files or any scheduler field) that quotes file:line for each
    item, lists who writes and who reads each interface, counts the tests it will
    touch, and ends with the smallest editable-file set plus the conflict risk
    from recent churn — the next executor prompt is then written from evidence,
    not from scrollback.

## Driving the executor process

Working form (confirm flags against `hermes chat --help` after upgrades):

```bash
cd <worktree> && test -z "$(git status --short)" && test "$(git rev-parse --short HEAD)" = <base> \
  && HERMES_HOME=<profile-home> HERMES_PROFILE=<profile> \
  hermes -p <profile> chat --query-file <prompt.md> --oneshot --in <worktree> \
         --provider <p> -m <model> --reasoning high --max-turns 250 \
  > <log> 2>&1
```

Run it in the background with completion notification. `--query-file` keeps the
long prompt out of argv; the gate chain inside the command doubles the prompt's
own gate. Then: grep the log for the session id and BLOCKED lines, record prompt
path, base sha and process id in the run-state file, and clean tree + pinned
HEAD before every relaunch.

## Budgeting the loop

- Default per phase: one review + one follow-up. An amendment by delegated
  authority is written BEFORE spending (extra calls, scope, hard cap, escalation
  when the last call also fails) and disclosed in the same report; a passing
  verdict never triggers one. Record every spent call's run id in the state file.
- After a STOP, the driver's own green checks do not merge the work; the next
  scoped review does, or the user does.

## Lessons from a multi-phase loop under a hard per-phase call cap

- **A reviewer can find NEW failure paths inside the mechanism the fix added,
  even after the original finding is resolved.** After reproducing, treat the
  fix's own design as the suspect: frame the next fix prompt as a design change
  ("this is a design change, not three patches") and name the new failure paths
  explicitly as required RED tests. Three erase-paths for one hold row surfaced
  as a NEW major in the round after the original fix shipped.
- **A gap/hold mechanism that a failure can erase** (a marker row deleted when
  the file goes away, a newer snapshot clearing an older hold) is one design
  with one shape: keep the held state in two independent stores (a DB row plus
  the exact bytes spooled aside) AND derive it from present-but-unmarked sources
  at decision time; clear it only when the exact bytes land or by an audited
  dismissal that can only ever make the held claims UNKNOWN, never verified;
  bound what it holds to claims recorded before the held evidence could have
  started; and when neither store can be written, skip the whole decision step
  for that run and exit non-zero so the failure route alerts.
- **Wall-clock order is not evidence after recovery.** "Created after the
  restart began" cannot prove "never activated" across a clock step-back or a
  lost history; a recovery window protects by elapsed-since-restart, not by
  comparing timestamps written on different sides of a clock jump. Reproduce a
  backwards step by swapping `time.time` in-process — no system-clock change.
- **Budget exhaustion with a finding still open returns to the owner.** Do not
  merge on your own checks and do not spend beyond the cap without a grant:
  verify the fix yourself, stage the scoped review packet, and ask "one more
  scoped call, or merge on my verification". The grants that authorised extra
  rounds usually name specific phases — assuming yours is covered re-opens a
  budget line.
- **Record design concessions in the triage file.** A round may resolve an old
  finding by acknowledging your design alternative (start-time vs receipt-time
  deadlines); the triage file, not the transcript, is what a later round cites
  when the same design point comes back.
- **Gate the packet send on your own hostile-caller suite run at the exact head
  the packet describes**, and paste the leg counts into the notes: the packet's
  central claim then carries your evidence, not the author's word.
- **Turn a reviewer's "what I would test first" falsifier into a named
  regression test in the fix prompt** ("a child started from the old tree
  survives activate, clock-step, restart, prune, then imports from it"): the
  next round's finding becomes this round's green evidence.
- **Write long prompt bodies with a file tool, not inline in a shell command**
  when the prose names services, gateways or restarts: a host-side command guard
  matches words in the command line and cannot tell prompt text from intent, and
  the blocked path is silent about why.
