# Adjudicating a routed review locally

Depth for the verify-results Appendix workflow: the routed reviewer has replied
with findings, and you — the producer — must settle each one with local evidence
before anything is fixed or re-approved. SKILL.md holds the rules (grade findings
individually, reproduce before acting, disclose that the producer reconciled);
this file is the recipe.

## The adjudication deliverable

One document beside the routed review, structured as the six passes:

1. **Result and provenance** — the routed verdict quoted unchanged; route receipt
   (requested vs reported provider/model, identity); run id; packet sha256 and
   coverage; the semantic limits of the packet (what it could not contain).
   When the harness truncated the packet, state the unseen portion as a list of
   the functions/sections it held — that list directs the local verification, and
   every finding about unseen code must be graded as a hypothesis to check, not
   as a defect.
2. **Dispositions table** — one row per reported finding: reported severity,
   disposition (accepted / partly accepted / rejected) and the LOCAL evidence that
   closed it. Rejections carry the refuting probe; acceptances carry the
   reproducing probe. No finding silently dropped or silently folded into a
   verdict.
3. **Hallucination check of the reviewer's own claims** — the citation audit below.
4. **Gaps and limits** — what the adjudication did NOT test (second machine, CI,
   live install, pairing) stated plainly, not implied away.
5. **Ranked next work** — fixes only. If the task was verification-only, state
   that no fixes were applied and list what stays open for a fix round.
6. **Reconciled verdict** — the routed verdict stands as delivered; a local
   adjudication never overturns it. Record which findings local evidence settled,
   which remain open, and the explicit line that the producer performed the
   reconciliation and the reviewer never saw the new proof.

## Settling-check patterns

### Mutation probes
A reviewer claim of the form "X slips past check Y" is settled by planting the
input: copy the real inputs to a scratch directory, mutate exactly the one field
the finding needs (a lockfile version field, a heading, a changelog line), run the
REAL checker CLI end-to-end, and capture the verbatim exit code and message. A
mutated run that passes confirms the gap; one that fails refutes the finding.
Run the checker the artefact actually ships, not a dev copy, and confirm the
control case (genuine drift) still fails — a checker that passes everything
proves nothing.

### Citation audit (programmatic, not by eye)
Resolve every `file:line` the reviewer cited against the real tree with a script:
split the anchor, read that line, record its actual text, count resolved vs
unresolved. On sliced packets, translate through the offset rule first. A named
file+line that genuinely does not exist is an inaccurate citation — do not use it
as evidence for OR against the underlying claim; re-check the claim at the
field's real location. When the packet carried numbered slices of one source,
reassemble the slices and byte-compare to the decoded source to prove the
manifest corresponds to the real tree.

### Truncated-packet adjudication
When the harness cut the artefact (the evidence basis names the omitted range or
the harness warned `EVIDENCE PARTIAL`), the review's value depends on how you
close the gap locally:

- **List what the omitted portion held before reading any finding.** From the
  real tree, name the functions/sections the reviewer never saw. Findings
  touching that code arrive as hypotheses — mark each 'unseen by reviewer' and
  settle it against the real file like any other claim. A reviewer that capped
  its own verdict for the truncation has done its job; the cap is information,
  not modesty to be argued away.
- **The omitted code can confirm or refute a hedged finding either way.** A
  'Medium confidence — the unseen worker may differ' finding split in practice:
  the stuck-job half refuted (the worker caught every exception), the orphaned-
  process half confirmed (nothing in the tree killed grandchildren). Verify each
  half separately against the real code; a hedge is two claims, not one.
- **Measure payload-level findings on the actual result, not arithmetic.** When
  a finding says a result is duplicated or oversized, serialise the real returned
  payload and count (`len(json.dumps(res))`), and compare the response's presence
  in each copy — an estimate of chars per token invites a wrong verdict where a
  byte count settles it.
- **Settle the reviewer's PASS-5 checks yourself before writing the report.**
  Their 'checks that would settle this' are runnable locally — config key
  presence, grep for the enforcement constant, the source line that decides a
  default. Run each and record verbatim output; findings settled this way convert
  the review from opinion into a verified defect list.

## Boundaries

- Adjudication settles findings; it does not re-approve.

### Packaged-artefact probes — the app, not dev mode
When the work is a packaged desktop app, settle "does the shipped build behave
right" against the actual artefact:

- **Shipped assets byte-match source**: extract the named files from the packaged
  archive (`@electron/asar` `extractFile`) and compare bytes/SHA-256 to source;
  record both hashes in a proof file.
- **Drive the real executable**: launch the packaged exe with a scratch
  `--user-data-dir` on a free port, attach over CDP (`connectOverCDP`), click the
  real view, assert rendered content (version, item counts, collapsed/expanded
  state), fetch bundled assets over the app's own HTTP origin, and record the
  app's own smoke exit code.
- **Grep the SHIPPED ui source for a selector before scripting the click** —
  controls sit where the shipped layout puts them, not where the dev-mode layout
  suggests; a wrong selector surfaces later as an opaque "target closed" failure
  that costs a re-run.
- **A smoke-mode app exits promptly by design**: functional assertions must
  complete before the process exits. Drop optional screenshot waits — after exit
  they fail as "Target page, context or browser has been closed" and discard an
  otherwise-passing run.
- **Launch the packaged exe through a hidden subprocess** (`CREATE_NO_WINDOW`) —
  never pop a window on the user's desktop.
- **A probe failure is not an app defect.** Fix the probe (selector, wait) and
  re-run before recording anything; record only the corrected run as evidence.

### Remote-content proof
To settle "the published source matches the reviewed revision": fetch the remote
tree (`gh api repos/<org>/<repo>/git/trees/<sha>?recursive=1`, assert
`truncated: false`), build the full path→(sha, mode) map from it, build the same
map locally from `git ls-tree -rz HEAD`, and assert the two maps equal — ALL
blobs, not a sample. Re-hash any shipped binary against its recorded checksum in
the same breath. Write both maps to a proof file so the claim is re-checkable.

## Boundaries

- Adjudication settles findings; it does not re-approve. The routed verdict stands until a NEW round, asked for by the user, reviews the revised work.
- Every claim resting on a local run quotes verbatim output and names the exact
  artefact or hash it ran against.
- Fixes are out of scope unless asked; the adjudication names the open findings a
  fix round must cover.
