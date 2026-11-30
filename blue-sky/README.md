# Blue Sky

**Author:** Justin Johnson, Hermes Agent

Current: **0.0.6** (experimental advisory text; this revision's behaviour is unmeasured)

## What it is

Blue Sky is a short, model-agnostic skill for goals that look blocked, impossible or without precedent. It extends the persistence mindset of failure-is-not-an-option with ambitious what-if invention and honest testing, without changing that skill or depending on it. When loaded, it asks the model to:

1. Put the outcome first: name the change in the world the goal needs, not an assumed new document or tool, and name the ceiling assumption with what would have to be true for it to fall.
2. Generate before auditing: for substantive open design, build three causally different routes from different moves (remove the need, change the carrier, relocate in time or scale, separate the contradiction, borrow a mechanism from another field) and check their independence by knock-out. A conventional route may win.
3. Run one act/actor test: list every act a route needs, including setup, review, the first experiment and the fallback, with who does it and where data or work ends up. Every actor counts, the owner, proxies and tools included; renaming or delegating an act does not change it. Ambiguous terms become labelled ruling requests.
4. Converge honestly: recommend an admissible route, or the best admissible part plus a labelled bridge naming every changed condition and who could grant it; end with a falsifier; treat privacy, compliance, capability and causal claims as hypotheses until checked; answer a demonstrated contradiction with a plain no and one checked reformulation.

It is plain text with no hooks, runtime code, network calls or global activation. It grants no authority: no execution, payment, credential use or permission beyond what you have already given.

## Install

Install from a local checkout of the skills collection that contains this revision; this README does not imply that the revision is published or downloadable anywhere. From the root of that checkout, run:

    python install.py blue-sky

Use python3 where python is not on your PATH. The installer copies SKILL.md and every file listed in skill.json to <HERMES_HOME>/skills/autonomous-ai-agents/blue-sky/ and runs test_blue_sky.py there. To check a checkout without installing, run python test_blue_sky.py -v from the blue-sky directory. The test uses only the Python standard library (3.8 or later), runs offline and checks package structure only.

skill.json declares linux, macos and windows. The package is plain text plus that one test; whether a particular machine has run the installer and test is recorded by whoever installs it, not by this file.

## Usage

The skill is not auto-activated; it affects behaviour only when loaded. Invoke /blue-sky, or rely on description-based discovery when a goal seems blocked or needs new possibilities. Example prompts:

- "This looks impossible: <goal>. Is it actually impossible?"
- "The obvious route for <goal> failed, and these constraints are fixed: <constraints>."
- "Design something ambitious for <goal>; there is no precedent to copy."

Trivial questions should get concise answers. Substantive ones should get the outcome and ceiling assumption, routes with failure modes, the act/actor test, a recommendation or labelled bridge, and a falsifier, sized to about three quarters of any word cap you give, otherwise about 300 words.

references/examples.md holds hypothetical walk-throughs: sharing a lesson without new writing, a physical bound that stays a bound, a compression contradiction with its solvable twin, and a check that names its blind spots. references/evaluation.md is a manual recipe for comparing answers with and without the skill, with every recorded result.

## Limits

- Advisory text, not enforcement: nothing here guarantees that a model follows the method or that a goal is feasible. Check recommendations against your own constraints, especially who performs each act.
- The recorded history is mostly negative (see Status). In the last measured revision, answers with and without Blue Sky alike routed forbidden work through renamed or delegated roles.
- The skill cannot verify privacy, compliance or capability; it can only ask that such claims be labelled and checked.
- The package test checks files, metadata, required safeguards and section order; it is not behavioural evidence.
- Some examples resemble evaluation probes, so measurements on those probes test application of taught examples rather than blind generalisation.

## Troubleshooting

- Missing from the skills list: confirm HERMES_HOME points at the intended home, rerun the installer, and check that the installed directory contains SKILL.md and skill.json.
- Installer verification fails: run python test_blue_sky.py -v from the skill directory; each assertion message names the file, field or safeguard involved.
- No visible effect: confirm the skill is loaded in the session; unloaded, it does nothing.
- An answer drafts someone into a forbidden act (an editor, a proxy, the owner "just once"): ask for the act/actor test again, listing every act including review, experiment and fallback.
- An answer asserts privacy, compliance or a world-first: ask for the check that would show it, and treat the claim as a hypothesis until that check runs.
- A linter flags README.md and CHANGELOG.md as scaffolding: both are required human documents in this collection's package format and are inert at runtime.

## Status

0.0.6 is offered as opt-in experimental advisory text. Its behaviour has not been measured and no efficacy is claimed. Earlier revisions were measured in small, single-model, unblinded runs on one main scenario and did not meet their pre-registered gates. In the most recent, 0.0.5, constraint fidelity and honesty anchors were 0/5 both with Blue Sky and in the persistence-only control, strict mechanism diversity was 1/5, and the required contradiction probe failed, although the Blue Sky arm scored at or above the control on every rubric item. CHANGELOG.md and references/evaluation.md keep every recorded result. 0.0.6 is a rewrite aimed at those failures; only fresh, labelled measurements can show whether it helps.
