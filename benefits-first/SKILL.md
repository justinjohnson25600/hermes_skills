---
name: benefits-first
version: 0.0.4
platforms: [macos, windows, linux]
description: "Marketing copy: rewrite features into benefits people buy."
author: Justin Johnson, Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [copywriting, marketing, feature-benefit, persuasion, messaging]
    related_skills: [verify-results]
---

# Benefits-First — Write What the Buyer Buys

People buy outcomes, not specifications. Feature-led copy tells the reader
what the product is or has; benefit-led copy tells them what changes in their
life. This skill is the transform: it takes feature-led copy — a bare draft or
one with a brief — and rewrites it so every claim ends at a reader outcome.
Use it before drafting (apply the chain, then write) and as an audit pass on
finished copy. It does not do positioning, pricing or channel strategy; it
converts the copy you already have.

## When to Use

- Writing or rewriting ads, landing pages, product pages, emails, cold
  outreach, proposals, product descriptions, CTAs, launch announcements.
- Before delivering any persuasive copy, as the final quality pass.
- Rewrite asks: "improve this sales page", "rewrite this product
  description", "make this ad more persuasive", "write a cold email for X".
- Diagnostic asks ("why isn't my landing page converting?") are analysis, not
  a rewrite commission: run the audit first, separate copy problems from
  unknown conversion causes, then OFFER the rewrite — never auto-apply it.

Don't use for: technical docs and API references (the reader wants the spec);
legal, safety or compliance copy (state facts, persuade nothing); UI labels
and microcopy.

## The Engine: So-What Until It Hurts

Every feature sentence gets the So-What chain, and you keep asking "so what?"
until the answer is about the reader's life, not the product:

    Feature   — what it is or has:    "an RMR test"
    Advantage — what that does:       breath analysis estimates the energy
                                      you burn at rest, not a formula's
                                      guess
    Benefit   — what changes for you: use that estimate as the starting
                                      point when you choose your next
                                      target — category: feeling
                                      (confidence)

The chain fails at the advantage. "It measures your metabolism" is still a
feature with better grammar — so is any "so you can" clause that restates
what the feature does ("so you can switch speeds", "so you can carry it").
The landing test: the last link must land on a consequence for the reader,
not a restated function — and tagging a category word separately does not
cure a restated advantage; the benefit text itself must land there. Judge
where the sentence LANDS, not where it starts: a sentence may open with the
product ("AuditFlow watches your controls…") as long as it finishes on the
reader's outcome. It fails when every clause stays on the product and none
reaches the reader. Sentence shapes for the benefit link: "so you can X",
"which means Y for you", "without the Z you dread".

The full worked example behind this chain (RMR test, before/after) is in
`references/examples.md` — read it before your first rewrite, and apply the
claim gate to every line you borrow from it: the example notes are
doctrines, not exemptions.

## Name the Reader First

Before chaining, name who this copy is for: who they are, what they believe
now, what outcome they want. Take it from the brief; if the brief is silent,
state your working assumption in the audit line. Ask the user when two
different readers would materially change the lead benefit. The dominant
benefit must be THIS reader's, not a generic buyer's.

## Map Every Feature, Then Add Proof (FABE)

1. Inventory the draft's features (including implied ones inside the CTA).
   A feature with no row is either dead weight (cut it, recording the cut
   reason) or unwritten value (chain it).
2. Chain each row Feature → Advantage → Benefit, then add **Evidence** per
   the claim gate below.

**The claim gate (canonical):** gate every ASSERTION — one sentence can
carry several. Each assertion is one of three kinds, and each kind has its
own honesty rule —

1. **Facts** (specs, numbers, credentials): must trace to the brief or an
   identified, user-confirmed source. A pasted draft is NOT confirmation
   on its own — confirm with the user, or treat its numbers as
   unconfirmed. A fact the user states in conversation (a memory, a
   report, the site's own copy) with no document behind it is still
   usable: attribute it to that statement and ask for the written source
   so it can be traced — never present a conversation-sourced fact as
   brief-traced, and never silently drop a fact the user gave. Never
   invented, never rounded up. Ask for essential missing facts; otherwise
   mark the question in explicit editorial mode or omit the claim in
   publishable mode. User confirmation of a draft does not substantiate
   an outcome: repetition is not substantiation.
2. **Gated promises**: performance, causality, comparisons, guarantees, and
   bounds — with or without digits. "Cuts close time in half", "runs all
   day", "the whole deck frame on one charge", "before your coffee's cold":
   an unnumbered bound or time claim is governed by exactly the same rule
   as its numbered version. Hedging ("can", "probably", "may") never
   demotes a gated promise to safe rhetoric. These need matching outcome
   evidence. With evidence, ship it. Without it:
   - explicit editorial draft: a visible answerable marker
     (`[EVIDENCE NEEDED: close-time data?]`) — a handover to a human;
   - publishable copy (the default): resolve the assertion — remove it, or
     replace it with a statement the evidence does support (softening
     wording alone does not resolve a gated promise: the underlying claim
     must change). Never remove only the marker: asked for publishable
     copy from a marked draft, resolve each underlying assertion with
     support, removal or supported replacement.
   - no reliable product facts at all: ask rather than invent.
   A capability that follows directly from a sourced feature may be stated
   ("brushless" → "no motor brushes to replace") only when it follows from
   the stated feature without assumptions about this product's performance
   or the buyer's circumstances; a measured outcome is never direct.
3. **Qualitative benefit language** ("less fatigue", "fits your review
   process"): craft rhetoric riding a real feature — allowed, as long as it
   invents no specificity, asserts no unconfirmed buyer history, and
   presents no rhetoric as data. Unconfirmed buyer situations get
   conditional framing ("If audit prep means spreadsheet archaeology…"),
   never an asserted history. **Precedence:** if a reasonable reader would
   infer performance, causality, comparison or fit from the sentence, the
   PROMISE rule applies to that sentence before the rhetoric rule does —
   rhetoric wording never rescues a gated promise.

Preserve the source's scope and qualifiers: an "estimate" stays an estimate,
a catalogue count stays a catalogue count. Keep required legal or safety
wording intact. For health, finance and other regulated claims, flag the
copy for qualified review — this gate is a craft standard, not clearance.

**Output mode.** Default output is publishable form: unmarked copy that
stands on its own (unmarked is not publication approval — it is the form
that must survive without a human pass). Markers exist only in explicit
editorial drafts and never ship: publishing requires resolving every
marker first — support, removal, or supported replacement — never just
deleting the marker text.

No brief? Inventory from the draft alone; rule 1 still applies: use
confirmed draft facts; if none are reliable, ask. The marker names a real,
answerable question back to the brief — that is the honest terminal state of
an editorial draft, and it counts as a pass; an invented statistic poisons
the copy and the skill.

Worked row (skeleton — full rewrite in `references/examples.md`):

    Feature:   20-minute breath-analysis RMR test
    Advantage: measures the calories you actually burn at rest
    Benefit:   targets built on your body's real number, so the next
               plan fits you — category: feeling (confidence)
    Evidence:  fact "20 minutes" traces to the brief. An accuracy-vs-
               formula CLAIM is a gated promise: outcome evidence, or
               marker (editorial) / remove-or-replace (publishable).

Note the CTA in the examples: "Book today" alone is a feature of your
booking form — it asks for action without a reason. Every CTA gets its
because (why act). Why-NOW is separate and gated: timing, scarcity or
deadline language ships only when a real, sourced constraint warrants it
("booking closes Friday" from the brief); otherwise give the reason to act,
not a reason to hurry.

## Benefit Categories — Pick the One That Sells

Buyers buy one dominant benefit, backed by the rest. Sort every chained
benefit into a category and lead with the one this audience actually buys:

- **Time** — faster, sooner, no waiting
- **Money** — cheaper, pays back, stops a leak
- **Risk** — safer, reversible, guaranteed, no lock-in
- **Effort** — easier, done for you, no learning curve
- **Status** — recognition, edge over peers, identity
- **Feeling** — confidence, relief, belonging, fun

Mismatch is worse than absence: a CFO buys risk and money, a consumer buys
time and feeling. Choose per audience, not per product — the named reader
above.

## Red Flags (feature-led telltales)

- **Pseudo-benefits**: a so-what clause that restates what the feature does
  ("so you can switch between power and precision") instead of landing on
  time, money, risk, effort, status or feeling. This is the most common
  near-miss — apply the landing test from the Engine, not just the phrase
  "so you can".
- Specs with no chain attached: "18V brushless motor" and nothing after it.
- We/our dominance: the copy talks about the seller, not the reader.
- Evaluative adjective stacks: "powerful, seamless, comprehensive" — claims
  with no mechanism. (Factual modifiers — "20-minute", "brushless" — are
  fine; they are features waiting for a chain.) Every evaluative adjective
  must trace back through a chain or go.
- Seller-side outcomes: "increases conversions" is the seller's benefit.
  Rewrite to the buyer's side of the same win.
- Vagueness where evidence existed: a claim left vague when the brief or
  draft HAD a number for it and you didn't use it. (No evidence for it?
  The gate's resolution paths — ask, mark, or remove — not a vague claim,
  are the honest states.)
- Asserted buyer history: "you've been sampling once a quarter", "your
  targets were averages" — stating the reader's past as fact. Conditional
  framing or nothing.
- Certifications treated as cuttable filler: a compliance or safety feature
  that is decision-critical for this buyer (SOC 2 for a CFO) stays as a
  short factual trust note. Substantiated credentials are facts; keep or
  cut them by the reader's buying criteria, never launder them into
  rhetoric.

## Procedure

1. **Inventory** the draft's features (include implied ones inside the CTA).
   No brief: inventory from the draft alone. Check: the list is complete
   against the brief or draft.
2. **Name the reader**: who they are, what they believe now, what outcome
   they want — from the brief, or a stated assumption in the audit line.
   Check: the reader is named; ask the user when the answer would
   materially change the lead.
3. **Chain** every feature to a benefit; sort benefits into categories.
   Check: every feature has a row whose benefit cell lands on a reader
   consequence (not a restated function), with its category word.
4. **Pick** the dominant benefit for the named reader and lead with it —
   headline, subject line, first sentence; for bullet-only copy, the first
   bullet. Check: the strongest claim is first, not buried under setup.
5. **Apply the claim gate** assertion by assertion: facts traced to the
   brief, a confirmed source, or attributed to a user-stated source
   (written source requested); gated promises evidenced or resolved per
   mode; rhetoric inventing no specificity. Check: zero invented assertions; no
   unnumbered bound or time claim its numbered version wouldn't survive;
   every `[EVIDENCE NEEDED: …]` names a real, answerable question; nothing
   gated survives into publishable copy unevidenced.
6. **Rewrite**: benefits as sentences addressed to the reader, CTA with its
   because (why-now only if sourced), dead features cut with the reason
   recorded. Preserve the brand's voice — the skill moves where sentences
   land, not who is speaking. Check: every retained feature sits inside a
   completed chain or ships as a sourced, decision-critical trust note;
   cuts recorded; use second person only where it fits the brand voice.
7. **Self-audit** against the red-flag list; fix every hit. **Reapply the
   claim gate to the finished copy before reporting the audit.** Check: zero
   hits. **Show the audit in your reply** — one line: named audience (and
   whether assumed), lead benefit, flags tested / hits found, claim-gate
   accounting (facts traced with source — brief, confirmed source, or
   attributed user statement with written source requested — gated
   promises evidenced or
   resolved per mode, rhetoric carried, consequential-claim dispositions),
   output mode (editorial draft or publishable copy), and dominant-benefit
   consistency across sections if the piece is long. Claimed success is not
   shown success.

For an independent critique of the finished copy, run it through
`verify-results`. A second model via `dev-pair` is an extra model call —
run it only if the user wants it.

## Pitfalls

- **Benefit-washing**: emotive claims with no feature behind them ("unlock
  your potential"). Every benefit must trace to a real feature through the
  chain, or it is fiction — delete it.
- **The claim gate is the anti-fabrication guard for this skill**: specs
  never quietly become outcome promises, and hedging, metaphors or dropped
  digits never make a gated promise safe. "200+ connectors" proves rollout
  speed only if the brief shows it; otherwise the promise resolves — the
  number stays a catalogue count.
- **Repetition is not substantiation**: pasting a draft's claims through
  the skill launders nothing; outcomes still need outcome evidence.
- **Space pressure causes feature-dumps**: when the copy must shrink, cut
  features first and benefits last.
- **Equal-weight benefit stacks sell nothing**: pick one dominant benefit
  per audience and let the others support it — including across a long
  page: later sections support the lead benefit, they don't restart the
  sale with a different one.

## Verification

- Re-run the red-flag list on the final copy: zero hits, every feature in a
  completed chain, CTA carries its because.
- Claim-gate accounting: every fact traced to the brief, a confirmed
  source, or attributed to a user-stated source (written source
  requested), every
  gated promise evidenced — or resolved per output mode (marker in explicit
  editorial drafts; removed or replaced in publishable copy), no
  specificity invented anywhere.
- Editorial-vs-publishable stated explicitly: gap markers exist only in
  explicit editorial drafts; publishable copy carries no placeholders.
- Multi-section consistency: headline, core sections and primary CTA
  support one dominant benefit per reader path.
- Reader simulation (run it, don't claim it): quote your first sentence,
  then state what a reader with zero domain knowledge now believes. If the
  belief is a spec, re-chain and repeat.
- Worked rewrites across three domains live in `references/examples.md` —
  complete editorial drafts beside their publishable versions, with kept/
  cut accounting. Match their shape; apply the gate to every line.
