# Changelog

All notable changes to the positive-thinking skill are recorded here.
Author: Justin Johnson, Hermes Agent.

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
