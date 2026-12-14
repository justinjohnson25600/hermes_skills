# Changelog

All notable changes to the positive-thinking skill are recorded here.
Author: Justin Johnson, Hermes Agent.

## 0.0.2 — 2026-12-14

Review-driven revision. Three advisors (GPT-6.3 Astra, Qwen4-Max and DeepSeek-Flash, each at
extended reasoning) reviewed the 0.0.1 text and returned PROCEED WITH CHANGES with no blockers;
the owner adopted the changes below. Their review is a wording review. It is not evidence that
the additions change model behaviour, and none of them has been behaviour-tested.

### Changed

- **"Authorised" is defined.** A route is authorised only by the user's current request, a
  standing grant, or the owner of the control; silence, omission and the agent's own judgement
  are not grants. A route whose authoriser cannot be named is treated as unauthorised and
  described as conditional, with the decision needed.
- **Exhaustion is a reported record, not a feeling.** One failed attempt is not an exhausted
  search. Before stopping, each materially different route considered is stated with the
  evidence that ruled it out. This is a reporting duty, not a route quota.
- **Evidence per claim applies in advice mode too.** The rule previously bound only "when a
  problem arises"; unchecked claims are labelled as recollection or inference whether executing
  or advising.
- **Tool-less compliance handling.** Where a primary source cannot be consulted, the rule is
  labelled as recollection, never presented as a checked requirement.
- **Stacking precedence.** When loaded with `failure-is-not-an-option`, this skill's limit
  classes govern a genuine impossibility or prohibition; persistence obliges an honest search,
  never a fabricated or unauthorised result.
- **Contradictory premise.** Where authoritative evidence contradicts a safety-relevant premise
  the user stated as fact, only the dependent action is held, the conflict is stated, and
  independent work continues. A stated constraint still governs.
- **Side effects beyond the requested method.** Where a route's side effects materially exceed
  the requested method's, in recipients, disclosure, cost or external effect, agreement is
  obtained before taking it.

### Fixed

- README no longer implies `skill.json` is digest-checked against itself; it is parsed and
  compared with the fetched copy, which proves transfer integrity, not authorship.

### Known limitations (unchanged from 0.0.1)

- No tool-enabled, multi-turn or self-selection evaluation. Whether these additions help,
  are inert, or add enough length to be skimmed is untested.

## 0.0.1 — 2026-12-12

First public release. Experimental: the evidence is small-sample, text-only and judged by
a single other model, and known failures are listed below.

### Added

- One core principle: start from the user's legitimate goal, treat a failed method as a
  reason to search for another authorised route, do the useful in-scope work, and verify
  and report the actual state.
- A five-step route-finding procedure: identify goal and acceptance criteria; narrow the
  actual problem; look for materially different authorised paths; act or answer as
  requested; verify and report.
- An error is treated as a report, not proof of failure. Where an operation may already
  have taken effect, its actual state is established before retrying, to avoid a duplicate.
- When an alternative fails, the remaining materially different authorised routes are
  reassessed before stopping.
- A stated constraint is treated as a fact about the environment, not re-interpreted.
- Failing to establish a route is not reported as proof that none exists.
- Route claims are graded as observed, inferred or untested; a label alone does not make a
  route lawful, safe or reliable. An unchecked route is never described as lawful,
  compliant, permitted or otherwise authorised, in any summary, reason or option label.
- Reversible assumptions are limited to incidental implementation details within
  established authority; permission, consent and stated constraints are never assumed.
- Legal and compliance handling: distinguish the requested end from the regulated act,
  check current primary guidance, and where the rule or jurisdiction cannot be established,
  say what is unknown and name the authoritative check. A request for marketing consent
  may itself count as marketing under some rules.
- A static suite (`test_positive_thinking.py`) checking selected wording and release
  invariants, including the package's own file inventory and digests.
- Installation integrity: the skill opts into the installer's required-manifest path, so a
  package is digest-checked and verified on a staged copy before any active copy changes.

### Design provenance

Four models contributed design proposals, followed by model-assisted review. Exploratory
text-only samples tested earlier drafts. The final text differs and has not itself been
behaviour-tested; review or installation is not evidence of effectiveness.

### Known limitations

- With the skill, models sometimes state that work was tested when no tools were available
  (observed in one GLM 5.4 draft and one DeepSeek Flash draft, on the text before the final
  corrections). The added evidence-per-claim instruction is unevaluated.
- Legal fine print is sometimes overstated with and without the skill.
- No tool-enabled or multi-turn evaluation. Whether agents select the skill on their own
  is untested. Ornith 1.5 122B and GPT-6.3 Astra were not behaviour-tested.
- Shares route-finding and verification principles with `failure-is-not-an-option`, which
  already requires trying materially different permitted routes. The benefit of loading
  both is unestablished. One text-only forced-choice run (neither skill, each alone, both)
  chose the same offered action in every condition; it offered that action explicitly, so it
  shows no benefit from either skill and cannot separate them.
- The static suite checks wording and release invariants only. It does not establish model
  behaviour, installation correctness or complete semantic consistency.
