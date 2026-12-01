# Blue Sky

**Author:** Justin Johnson, Hermes Agent

Current: **0.0.7** (experimental advisory text; this revision's behaviour is unmeasured)

## What it is

A short, model-agnostic method for ambitious goals that seem blocked or lack precedent. It complements failure-is-not-an-option without depending on or modifying it. It asks the agent to name the real outcome, challenge the ceiling assumption, invent causally distinct routes, audit each act and actor, recommend an admissible route or labelled bridge, and end with a test that could refute an uncertain assumption.

0.0.7 clarifies explicit invocation, stacking priority, evidence status and compact answers. A full route must independently deliver the whole outcome: partial supports are labelled as such, and fewer than three justified routes is an honest shortfall, not a padded success. A conventional route may win.

This is content-only advice: no hooks, runtime services, network calls, provider dependency or global activation. It grants no authority. Literal constraints, demonstrated bounds and existing authority govern even when persistence is also loaded. The core's "No paid action or credential use" restriction is unchanged; this release does not silently turn existing access into permission for a new action.

## Install

From an up-to-date checkout of this collection, run:

    python install.py blue-sky

Use python3 if needed. The canonical installer fetches the collection's published default branch; a local checkout alone is not an immutable installation pin. Release maintainers must qualify and deliver an immutable source revision and read back the actual installed files. Run the package test from a frozen checkout for an offline source check:

    python blue-sky/test_blue_sky.py -v

The installer copies SKILL.md and every skill_files entry in skill.json to <HERMES_HOME>/skills/autonomous-ai-agents/blue-sky/ and runs test_blue_sky.py. Its standard-library-only Python 3.8+ tests are offline package checks, not behavioural evidence. The metadata declares linux, macos and windows; native platform execution is established only by actual release receipts, never by that declaration.

## Usage: explicit request, not automatic application

Apply the method only on an **explicit user request**, such as:

    /blue-sky Explore this blocked goal: <goal>. Fixed constraints: <constraints>.

Or stack it explicitly:

    /failure-is-not-an-option /blue-sky <goal and constraints>

A natural-language request to use this skill also qualifies. Installing it, description-based discovery or loading alone is not opt-in to apply it. This is **not a runtime activation guard**: the text instructs the agent; it cannot enforce how a host loads or uses skills. No always-on instruction or default is changed by installation.

The compact response order is outcome/hard constraints, routes/failure modes, recommendation or labelled bridge, then falsifier. The ceiling assumption is evidenced, assumed or unknown; material assumptions and holds remain visible. Full act/actor auditing still covers setup, work, review, experiment and fallback, including the owner, proxies and tools. Keep trivia concise. Target three quarters of a stated word cap, otherwise about 300 words; do not hide compliance evidence to save space.

## Examples and evaluation

references/examples.md contains invented, unrun walk-throughs. The workshop labels one complete candidate and two partial supports rather than falsely claiming three independent routes. Buying its paid gauge is held as a changed task/constraint, not delegated to the owner as a loophole. The physical bound, exact compression bound and CSV record-count caveats remain.

references/evaluation.md preserves the frozen scenario, rubric and every recorded result. Its prospective 0.0.7 adoption protocol separates taught-case continuity from held-out generalisation, requires actual native-loaded/stacked exposure, explicit honesty definitions, zero critical violations and meaningful utility/non-regression criteria. It makes no automatic model calls and grants no spending or credential authority. A paid behavioural pilot needs its own explicit scope and budget.

## Limits and status

- **Unmeasured:** neither 0.0.6 nor 0.0.7 has a behavioural result. No efficacy, superiority or broad-reliance claim is made.
- Earlier measured variants failed their gates. In the last measured 0.0.5 run, fidelity and honesty anchors were 0/5 in both arms, strict mechanism diversity was 1/5, and the required contradiction probe failed. These records are preserved, not re-graded.
- The core contrast and reference examples resemble the frozen no-writing scenario and several pressure probes. Such tests measure application of taught examples, not blind generalisation. A new scenario is not held-out if its answer or equivalent constraint structure is taught in the supplied guidance.
- Structural matches, move-family counts and the 16-test inventory do not prove that a model follows the method, respects privacy or produces useful inventions. Recommendations remain hypotheses until checked.
- No benchmark win can itself grant execution, payment or credential authority. A bridge states every changed condition, the remaining gap and who could grant it; an unknown is a named hold.

## Troubleshooting and rollback

- Missing from the catalogue: confirm the intended HERMES_HOME and complete seven-file directory, then query the native catalogue and load the main document/support files under that home. A root-home listing does not prove another profile works.
- Test failure: run python test_blue_sky.py -v inside the installed directory; inspect its actual 16-test identity set and zero-skip count. A green wrapper or smaller suite is not sufficient.
- Unexpected application: remind the agent that explicit invocation is required; inspect actual loaded/applied skills. Text is not an enforcement mechanism.
- Wrong answer shape: ask for the compact response order, not another recital of the rules.
- Delegation or renaming evades a ban: request every actor and actual act, including review, experiment and fallback; do not silently exempt the owner.
- Privacy, capability or world-first assertions: request the supporting check and its blind spots. A design is not proof.
- README/CHANGELOG scaffolding warnings: these are required inert human documents in the collection format, not runtime code.
- Before an update, preserve the complete existing skill and its hashes. Keep opt-outs and honed copies intact. Roll back only to a known, approved complete published package, then repeat tests and native loading; never reset an entire profile to roll back one skill.
