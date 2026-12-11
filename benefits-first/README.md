# benefits-first

Rewrites feature-led marketing copy into benefit-led copy — the transform an
LLM applies when you ask it to make copy sell. People buy outcomes: what the
product does *for them*. Most copy, including copy from strong models, stops
at the feature or at a half-translation ("so you can switch speeds") that is
still a feature in disguise. This skill gives the model a mechanical method
for finishing the trip to the reader's life, and a guard list that catches
the near-misses.

## What it does

When loaded, the skill makes the model:

1. **Chain every feature** through Feature → Advantage → Benefit until the
   last link lands on a buyer outcome (time, money, risk, effort, status,
   feeling) — the "so-what until it hurts" engine, with a landing test that
   kills pseudo-benefits.
2. **Name the reader** before chaining — from the brief, or as a stated
   assumption — and lead with the dominant benefit THAT reader buys,
   instead of stacking equal-weight claims that sell nothing.
3. **Gate every assertion without inventing evidence** — facts trace to an
   identified source; gated promises (performance, causality, comparisons,
   bounds — with or without digits; hedging never exempts) get matching
   outcome evidence, or in explicit editorial drafts a visible
   `[EVIDENCE NEEDED: …]` marker (publishable copy — the default — gets
   the promise removed or replaced; markers are a human handover, never a
   publish state). Repetition is not substantiation: a claim copied from a
   draft still needs outcome evidence to become an outcome claim.
4. **Audit itself against a red-flag list** (pseudo-benefits, spec dumps,
   seller-voice, evaluative adjective stacks, asserted buyer history, CTAs
   without a because) and show the audit line in its reply. The audit is a
   self-check, not proof: it shows the gate's decisions, not that the copy
   will convert.

## Why

"Features tell, benefits sell" is a familiar rule in copywriting and the
most often skipped — by humans and by models. The method behind the skill is
the standard FAB/FABE chain (Feature–Advantage–Benefit–Evidence) plus
per-audience benefit-category selection; the skill's contribution is turning
that into checkable steps a model actually follows, with worked before/after
examples across three domains (local fitness service, B2B SaaS, e-commerce
product bullets) in `references/examples.md`.

## Install

Inspect the release, then copy the `benefits-first/` folder into the active
profile's skills directory, e.g.
`~/.hermes/skills/productivity/benefits-first/`. Do not pipe an installer
from a mutable branch straight into an interpreter. Loading behaviour
(when the skill activates, and how to load it explicitly) is documented at
https://hermes-agent.nousresearch.com/docs — on this install it loads when
a copywriting/persuasion task appears, or on asks like "rewrite this
product description", "make this ad more persuasive", "improve this sales
page".

## Usage

Ask for the rewrite with the copy pasted or referenced:

- "Rewrite this landing page benefit-first: <copy>"
- "This email is too feature-rich — fix it."
- "Write a cold email for <product>, benefits first."

Default output is publishable copy: unmarked, with unevidenced promises
removed or replaced rather than marked. Ask for an editorial draft if you
want to see the open questions: it carries `[EVIDENCE NEEDED]` markers
showing exactly which claims would strengthen with real data. If you have a
brief with real numbers (trial results, benchmarks, prices), include it:
evidence in, proof out. No brief? Use confirmed draft facts; if none are reliable, ask. The copy
still ships benefit-led — that is the intended, honest result, not a
failure.

## Limits

- It rewrites copy; it does not do positioning, pricing or channel strategy.
- It cannot invent proof. If the brief has no evidence, publishable copy
  resolves the claim and editorial drafts mark it. Supply the evidence and
  re-run for the stronger version.
- The red-flag audit is a craft guard, not a conversion prediction and not
  legal clearance: regulated claims (health, finance) still need qualified
  review. No skill can promise a lift without a test.

## Troubleshooting

- **Copy still reads feature-heavy** → ask the model to run the skill's
  Procedure explicitly and show the audit line; the audit names every hit.
- **Too many `[EVIDENCE NEEDED]` markers** → that is your brief, not the
  skill. Feed it the missing numbers and re-run.
- **Skill not loading** → check the install path
  (`~/.hermes/skills/productivity/benefits-first/SKILL.md`) and that your
  ask mentions copy, ads, landing pages, emails or product descriptions.
- **Suspect a broken install** → run the mechanical self-check (file- and
  convention-level checks only — it validates structure, not copy
  quality): `python3 ~/.hermes/skills/productivity/benefits-first/scripts/verify_benefits_first.py`
