# Several reviewers, arbiters and confirmation rounds

Use this when the user names more than one reviewer, asks for one to decide, or
wants a primary review followed by a confirmation review. The single-reviewer
rules are in SKILL.md; this file adds the sequencing and bookkeeping. Every
reviewer is a separate paid run, and the choice of reviewers belongs to the user.

## One run per reviewer, one file per report

- One `devpair verify` run per named reviewer, plus one arbiter run if one is named.
- Save each valid report verbatim to its own file, under a provenance header:
  run id; requested and reported provider and model; route identity; coverage;
  and the independence caveat (same family, unverified family, and so on).
  Never overwrite an existing report file. Review runs are evidence.
- Keep a short route-audit note listing every attempt that is not a valid
  opinion: a fallback answering as another model, a wrong-model route, an auth
  or quota failure. Give the run id and the reason for each. Tell the arbiter
  to ignore those as opinions but to account for them.

## The arbiter

- Send the arbiter every valid report plus the source artefacts as `--files`.
- Ask it to reconcile agreement and dissent, separate recommendations from
  facts that still need ground-truth checks, keep the six-pass format, state
  its independence limit, and claim no check it did not run. A bare "REVISE" is
  not a usable result.
- Run the arbiter's PASS 5 checks yourself and record the output. Consensus is
  not verification: reviewers share the packet's blind spots, so a unanimous
  report is a list of checks to run, not a verified result.
- Grade the arbiter like any reviewer: `--dry-run` first (report files inflate
  the packet toward the caps), then the route receipt and `coverage: complete`
  from `--json`.

## When a named model is unavailable

For a quota exhausted with a reset date, an auth refusal, or a model name that
does not exist, stop and ask the user how to close the review. The options are:
wait for the reset, accept a fallback as what it actually is, or accept a
same-family review. Quote the provider's own error and state the independence
cost of each option. Do not choose for the user, even when a standing rule
seems to forbid pausing: an unanswered question is not a declined one.

## Primary and confirmation

- The primary reviewer runs on a fresh packet with no earlier review history.
  That is what makes its independence real.
- The confirmation reviewer then reviews the revised artefact. Put the
  primary's verdict and the builder's per-finding triage in its packet. It must
  confirm or refute each primary finding by quoting the revised text, check that
  the fixes introduced no new error, and end with its own verdict.
- Never show the primary reviewer the earlier rounds' findings. That turns it
  into a rubber stamp.

## Triage and binding

- Triage each finding as accept, moderate or refuse, and record the triage in
  the packet. Accept by fixing it. Moderate when the fix as proposed would break
  the product's own conventions: fix the underlying defect, keep the structure,
  and state what was moderated and why. Refuse only where the brief explicitly
  names the item as mandated. An unrecorded moderation makes the confirmation
  reviewer re-litigate it.
- Bind each round to one canonical hash. Hash the shipped bytes, quote that
  hash in the prompt, and make every hash-bearing field in any log or manifest
  match it before the round starts. Two different hashes for one artefact in
  one round cannot be reconciled, and the reviewer should refuse the round.
