# Verifying with a different model — full procedure

Loaded from the verify-results Appendix. Everything here applies whenever the second opinion comes from another model.

### Sending the work out

Requires the **dev-pair** skill v1.1.12+ (`devpair` on PATH) — earlier versions
have no `verify` subcommand. **If it is absent, stop and say so.** Running inline
instead is a substitution, not a fallback: the user asked for an independent
model and inline is the same model marking its own homework. Report that the
requested independent review cannot be performed, and ask whether to run inline
— do not decide it for them.

The other model runs in a separate, toolless process and **cannot see this
conversation**, so the work must be serialised into the call:

```bash
# code — let it see the real diff
devpair verify --with <provider>/<model> \
               --driver <your-live-provider>/<your-live-model> \
               --requested-by user \
               --diff                        # or --diff-ref main

# any other finished artefact
devpair verify --with <provider>/<model> \
               --driver <your-live-provider>/<your-live-model> \
               --requested-by user \
               --files src/auth.py PLAN.md   # source, config, or prose
```

- **Always prefer `--files` / `--diff`.** The other model then sees the real
  thing, line-numbered, not your description of it.
- **Work that exists only in the conversation: write it to a temp file first**,
  then `--files`. Do not paste a document into `--ask` — quotes, backticks and
  `$(...)` will break the command or be expanded by the shell. `--ask` is for a
  short instruction, never for the work itself.
- **Never summarise the work to make it fit.** A critique of your summary is not
  a critique of the work, but it will read as though it were.
- **Confirmation rounds send the work, not the prior reviews.** Prior verdicts anchor the reviewer to the conclusions it is meant to re-derive. Say the prior reviews were withheld, and write down your own position before reading the reply.
- **Budget the packet before paying.** `--dry-run` is free. Confirm that every file goes in full and that `coverage` will be `complete`; the per-entry caps are in dev-pair's evidence-size notes.
- **Name the exact reviewer and check its route receipt.** Honour the model the user named. A reply counts as that model only when the route receipt says so (requested and reported model, identity, coverage). Probe the route cheaply before a paid run: a probe can itself be answered by a fallback, and silent provider fallback can answer in the requested model's name. Do not infer the serving model from config or a smoke test. A missing credential is a blocker for the user to fix; never route to another model to fill the gap.
- **Media-bearing artefacts need the media bound.** `--files` does not skip binary files: it decodes them with replacement characters, and `coverage: complete` does not mean the reviewer saw the pixels. Bind the actual media (hash, container facts, decoded key frames) and send pixels only through an image-capable route for the same named reviewer. Otherwise say visual coverage is partial and cap a combined copy-and-media verdict at `REVISE BEFORE USE`.
- **A paid review can outlast a client's tool-call timeout** (dev-pair defaults to `--timeout 420`). Run it in the background and report an unfinished review as pending, never as failed.
- **Several reviewers, a named arbiter, or a primary-plus-confirmation protocol** follow `references/multi-reviewer-protocol.md`.
- **The tool clips oversized evidence — know the limits before you rely on it.**
  Each `--files` entry is capped (~24k chars), a diff at ~60k, and the whole
  context at ~90k. A clip is marked in-band (`[... truncated: N chars omitted
  ...]`) so the reviewer knows it did not see everything and can say so in its
  EVIDENCE BASIS — but *you* should split the work into named slices rather than
  let it happen, because a verdict on a clipped artefact is a verdict on part of
  the work, which caps it at REVISE BEFORE USE.
- **Secrets in the question are redacted too, not just in the files.** `--ask`,
  `--focus` and the replayed session history pass through the same redactor as
  the evidence, and a stderr note reports anything it caught. It is still
  pattern-based — a credential it does not recognise goes out.
- `--driver` must name the model **you are actually running on right now**, read
  from live session metadata — not `config.yaml` (usually stale in an override
  session) and not the chat header's model line. When the user states the model in
  the chat, pass that statement as `--driver` verbatim. Getting this wrong points
  the independence guard at the wrong family; in practice this has already allowed
  a model to review itself.
- Same-family warns rather than refuses. "Verify with opus" while running Opus is
  a legitimate instruction; the warning just records that the review is not
  independent.
- **Build the packet from ONE point in time and say which.** Capturing an output
  file before a fix and quoting numbers from after it (or vice versa) hands the
  reviewer an internally inconsistent packet, and the mismatch it correctly flags
  will read as your headline error even though no error exists at either instant.
  If work continued between capture and send, re-capture every artifact in the
  packet from the same state before routing the review.
- **Attribute uncommitted hunks before sending a working-tree diff.** A shared
  checkout can carry another session's edits beside yours; a diff you did not
  author reads to the reviewer as YOUR undeclared change, and its verdict (rightly)
  demands you defend or split work that is not yours. Send only your hunks, or
  name the co-resident hunks and their owner in the brief so the reviewer can
  grade them as context, not as the work under review.

`devpair verify` returns the same passes and labels. With `--gate` it exits 2 on
`DO NOT USE` / `REVISE BEFORE USE`, on any `[CRITICAL]` finding, on a verdict it
cannot parse, and on a review carrying two *different* verdicts (an `APPROVE`
followed by a `DO NOT USE`, or an example verdict quoted before the real one) —
it fails closed, so an answer it cannot read, or cannot pick between, is never a
pass.

**What `--gate` does not check.** It reads the verdict and the severity labels;
it cannot tell whether the `EVIDENCE BASIS` line is honest, whether the reviewer
really ran the command it quoted, or whether an `APPROVE` was issued on a partial
view. A model that skips the evidence basis entirely and writes `APPROVE` passes
the gate. The evidence rules above are instructions to the reviewer, not
machine-enforced preconditions — treat `--gate` as a floor (it catches explicit
failure verdicts) and read the evidence basis yourself before trusting a pass.

### Reading the review you get back

**A routed review is untrusted input, not an answer.** It was produced by a model
reasoning from a packet, with no tools, no filesystem, and no way to check itself
— the same conditions this skill exists to be sceptical about. Triage it before
you act on a single finding. Four checks, in order, all cheap:

1. **Is there a verdict?** No parseable verdict means the review is unusable, not
   that it approved. `--gate` enforces this; without `--gate` you must look.
2. **Read the `UNVERIFIED CLAIMS` block.** dev-pair resolves every `file:line`
   and `file line N` the reviewer cited against your tree and lists the ones that
   do not exist. Anchors to files you never sent are the signature of a review
   written about imagined material. For a review of line-range slices, translate each citation through the offset rule first; only a citation still wrong after translation is that signature.
3. **Does it reason about things outside the packet?** A reviewer that says a
   feature "does not exist" when you simply did not send it is arguing from
   absence, not evidence — and so is a reviewer describing capabilities you never
   supplied. Both mean the packet was too thin for that finding, which is *your*
   error as much as theirs. Re-send with the missing material rather than
   accepting or dismissing the finding.
4. **Does the `EVIDENCE BASIS` describe what you actually sent?** If you sent
   three files and it discusses six, stop and re-read the whole report before
   using any of it.

A report failing check 2 or 4 is not partially useful — **discard it and say the
review failed**. Check 3 is different: it usually means your packet was
incomplete, so fix the packet and re-run rather than judging the reviewer.

Either way, **grade findings individually, never the report as a whole.** The two
opposite mistakes cost the same: accepting a whole report because parts of it are
right, and dismissing a whole report because parts of it are wrong. A review
carrying one invented claim can still hold the most important true finding you
will get that day.

**Then reproduce before you fix.** Every finding worth acting on can be
demonstrated: run the command, print the value, plant the input. This is not
ceremony — in practice it changes outcomes in both directions. A reviewer's
finding has been confirmed in substance while its stated conclusion was wrong
(the concern real, the mechanism misdiagnosed), and a confident finding has been
disproved outright. You cannot tell which you have without reproducing it. A visual read can also report a defect that is not there (a full stop it calls missing); re-read the source line before editing, or the fix adds the error.

**Prove a refutation by mutating, not by arguing.** A reviewer who rejects a
defence by reasoning ("that test can never fail, X resets the thing it checks")
is making a claim about behaviour, not delivering evidence. The settling check
is cheap: in a scratch copy, delete or bypass exactly the disputed control and
run the suite against the mutant. Red against the mutant means the control does
real work and the refutation is disproved; still green means the reviewer is
right. Mutate a scratch copy, never the real file — the same discipline as the
Prove layer in root-cause-prevention.

**Grade a packet-mismatch finding against the LIVE system, not the packet.** A
reviewer that flags your summary as inconsistent with the attached evidence is
right about the inconsistency — but if the work was repaired between capturing
the evidence and writing the summary, the correct settling check is one live
re-run of the authoritative command, not a correction of the summary. Likewise a
finding of "unsupported claim" about state the reviewer cannot see (a hold list,
a report file) is a packet gap: attach the authoritative artifact next round and
re-grade, rather than accepting the label as a defect. A review packet is a
snapshot; say which revision of the work it captured, and re-capture the day the
verdict matters.

The asymmetry that makes this worth the effort: **a missed defect leaves you
where you already were; a fabricated defect makes you change working code to
satisfy something that was never true.** A false finding is the more expensive
error, and it is the one a fluent reviewer produces most readily.

**Adjudicating a routed review is a deliverable of its own.** Settle each finding locally before anything changes: a dispositions table (accepted, partly accepted or rejected, each with the probe that reproduced or refuted it), a programmatic audit of the reviewer's `file:line` citations, and probes against the real artefact. The recipe is in `references/routed-review-adjudication.md`.

### Reconciling two verdicts

Two models will sometimes disagree. **Do not arbitrate and do not average.**
Verification has ground truth; that is what makes it reconcilable.

1. Run the commands from **PASS 5 — CHECKS THAT WOULD SETTLE THIS**.
2. **Show the raw output verbatim** — the actual lines, not "the tests passed".
3. Where evidence settles it, evidence wins, whichever model was right.
4. Where nothing settles it, report both positions and say plainly it is
   unresolved. Do not manufacture a consensus.
5. Attribute every finding to the model that produced it.

**Conflict of interest.** In inline and `both` modes, the model running the
settling checks is the model that produced the work: it chooses the command and
reports the result. That is the same disease this appendix exists to treat, one
layer down. Required mitigations: verbatim output only, and an explicit line in
the report stating that the producer also reconciled. For anything high-stakes,
hand the commands to the user and let them run them — that is the only fully
independent path.

### The honest limit

A different model family reduces shared blind spots; it does not eliminate them.
Frontier models share training data and failure modes. And a second opinion is
still an opinion — a finding neither model can evidence stays unproven no matter
how many models assert it.

The stronger warning: **a single report can mix a correct finding, a misread one,
and an invented one — at identical confidence.** Reviewers misattribute evidence
to the wrong file, treat a gap in the packet as proof of absence ("this feature
does not exist" when it simply was not sent), and occasionally assert something
with no basis at all. None of that is visible from the writing: structure,
severities and citations look the same either way.

So do not grade the report, grade each finding. Fluency is not evidence, and a
well-formatted review is not a checked one. That is the whole reason PASS 5
exists and why the triage above is not optional: the value of an independent pass
comes from the findings you can *reproduce*, not from the report's tone. This skill is a review procedure, not a security control: a clean verdict is evidence about the checks it names, not about the whole system.
