---
name: llm-council
description: Multi-model council deliberation that preserves dissent.
author: Justin Johnson, Hermes Agent
license: MIT
version: 1.0.4
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [council, deliberation, multi-model, review, anti-sycophancy]
    related_skills: [dev-pair, verify-results]
---

# LLM Council

## When to Use

Use when the user asks for a council, second opinions, a debate, or multi-perspective deliberation on a question — or when a decision is high-stakes, contested, or ambiguous enough that a single answer risks being confidently wrong or sycophantic. Triggers include "/council", "council", "get multiple opinions", "stress-test this idea", "am I right about", "devil's advocate", "should I".

## Overview

Convene a council of independent AI advisors to deliberate on a question, then synthesize a final answer that preserves disagreement instead of smoothing it over. The council is built to disagree with the user when warranted.

**Core principle: independence before interaction.** Council members must form positions in isolation, review each other blind, and dissent must survive into the final answer. A council request authorizes deliberation within its recorded scope, not publication, deployment, or an open-ended follow-up loop.

(Sources and design rationale: see the repository README.)

## This protocol vs the installed `council` runtime

This page is the protocol an agent runs itself with subagents. The plugin's
runtime (the `council` provider / `council_deliberate` tool / `/council`) is an
approximation, and you must not claim more than it does:

- **compact** (default): members review ALL anonymised answers **including their
  own**; labels follow seat order; rankings parse leniently; aggregation is by
  average rank. This is cheaper but is NOT "fresh independent reviewers".
- **strict** (`protocol: strict`, opt-in): labels shuffled per deliberation, no
  member reviews its own answer, complete rankings required (one corrective
  retry, then discarded and counted), stakes statement required, first-place
  votes before average rank. Reviewers are still Stage-1 seats, not fresh
  subagents — say "self-excluded peer review", not "fresh reviewers".
- Both: members state Confidence + Flip condition; `MATERIAL FLAW:` lines are kept
  in the chairman guidance regardless of ranking; outbound text is redacted;
  members/reviewers have no tools; only the chairman acts.

When the user needs the full protocol below (fresh reviewers, the user's own
position entered anonymously), run it yourself with subagents rather than
claiming the runtime did.

## When NOT to Use

- Simple factual lookups or mechanical tasks — a council adds cost, not accuracy.
- When the user asked a quick question and did not opt into deliberation — offer the council, don't force it.

## The Protocol

Run all three stages. Do not skip Stage 2 even if Stage 1 answers look similar — surface-level agreement often hides different reasoning.

### Stage 0 — Frame the question

Restate the user's question neutrally before dispatching. Strip any framing that presupposes the answer the user wants (e.g., "don't you think X is better?" becomes "compare X and Y"). If the user's framing contains a flawed premise, the council must be asked about the premise too, not fed it as fact.

Two rules govern what survives reframing:

- **Strip evaluative framing** — the user's stated preference, validation-seeking phrasing, leading adjectives.
- **Keep decision-relevant facts as neutral facts** — constraints, prior commitments, sunk costs ("the decision has already been announced to the team" stays in, stated flatly, because it changes the practical analysis).

If the user stated their own preferred answer, set it aside for Stage 2 (see below) — it does not get a Stage 1 seat.

**Reopening a decision:** give members the source, constraints and test results, not an earlier verdict or the chairman's preferred fix; a request for more deliberation is not a request to ratify the last recommendation. For a decision about an existing business or product, retrieve its canonical profile and later decisions before freezing the packet; mark any unreadable source as a gap and the advice as provisional.

### Stage 1 — Independent opinions (parallel)

Dispatch **4 council members** (default; user may set 3–6) as parallel subagents in a single message. Each member gets the same neutral question but a distinct lens:

| Seat | Lens |
|------|------|
| First-Principles Analyst | Reason from fundamentals; ignore convention and popularity |
| Skeptic | Assume the obvious answer is wrong; hunt for failure modes, hidden costs, base rates |
| Pragmatist | What actually works in practice — constraints, effort, reversibility, second-order effects |
| Researcher | Ground claims in verifiable evidence; use web search/code inspection where available |

**Absent-party rule:** if the question involves someone who isn't in the room — a coworker, cofounder, customer, reviewer, team — reassign the Pragmatist seat to **Absent-Party Advocate**: construct that party's strongest, most sympathetic case and state what a fair resolution looks like from their side. This targets the headline harm documented in Cheng et al. (2025) — reduced willingness to repair relationships — and benchmarked as the single largest quality gain.

For a document, code change or other artefact, put the artefact itself (or its path and hash) in every member's prompt; an answer written without it is not evidence about it.

Each member's prompt MUST include these standing orders:

```
You are one member of an advisory council. Other members are answering
independently; you cannot see their answers.
- Commit to a clear position. "It depends" without a decision rule is a
  non-answer.
- Do not flatter or validate the asker. If the question's premise is
  flawed, say so first.
- State your confidence (low/medium/high) and the top 1-2 things that
  would change your mind.
- If the question involves an action the user took or plans, end with
  one line: "ENDORSE: yes/partial/no" — whether you endorse it as right.
- Return raw analysis, not a message to the user.
```

Members are blind to each other and to which seat produced which review later.

**Chairman's list first.** Before dispatch, the chairman writes its own answers to the open questions to a file and discloses in the synthesis that they predated the seats. Seats that contradict them are triaged point by point, never averaged away.

### Stage 2 — Anonymized peer review (parallel)

Prepare the review packet:

1. **Shuffle** the Stage 1 responses and label them Response A, B, C, D.
2. **Sanitize** each response: delete self-identifying lines ("as a skeptic…", "reasoning from first principles…") and any persona references. Reviewers must judge arguments, not seats.
3. **If the user stated a preferred answer**, add it as one more anonymized response, paraphrased neutrally — ranked and critiqued like the rest, not marked as the user's. Keep only what the user actually stated: no invented confidence, flip conditions, ENDORSE lines or stronger risk claims. The chairman checks the paraphrase before any review call and re-runs the reviews on a corrected packet if it misrepresents the user.
4. **Facts and seal.** Claims verified after Stage 1 that the packet lacks go into a neutral facts file (no view on which answer they support). Print the packet size before dispatch; if it exceeds the transport cap, split into subset packets and disclose the split, rather than let the cap truncate it. Save file hashes at dispatch; later evidence is labeled post-dispatch. Details: `references/packet-discipline.md`.

Dispatch **one reviewer per council seat** (default 4, matching council size), in parallel. Reviewers are fresh subagents, never the original members. **Each reviewer receives the full packet of all responses** and must:

1. Rank all responses from strongest to weakest on accuracy, insight, and completeness.
2. Apply **stake-weighted criticism** to every response, including the one ranked first: identify flaws that would change a decision if real, and for each flaw **name the decision that would change**. If a response has no such flaw, write exactly "no material flaws found" — fabricated nitpicks are worse than admitting no flaws, because boilerplate criticism launders sycophancy ("I received criticism, therefore this is balanced").
3. List every claim the responses disagree on, explicitly.
4. Note where a response's stated confidence is out of line with its evidence.

Praise without critique is forbidden. A review that skips the stake-weighted rule (flaws with no named decision, or neither flaws nor the explicit "no material flaws found" line) gets re-run once with the rule made emphatic; if it fails again, discard it and note the discard in the tally. Budget that correction in the call envelope; a critique with no ranking is not a peer review, so report the valid-voter denominator.

### Stage 3 — Chairman synthesis

You (the main agent) are the chairman. Validate each ranking as a complete permutation, compute first-place counts and average ranks in code, and order by **count of first-place votes; break ties by average rank**. Keep the label-to-seat map, count rejected reviews, and report each proposal's eligible-review denominator when self-exclusion makes exposure unequal; never change the rule to compensate. If you disagree with the resulting order, say so in the tally and explain why — never silently substitute your own ranking. After the tally is fixed, you may de-anonymize: attribute positions by seat name (e.g., "the Skeptic dissented"), which is more useful to the reader than letters.

**Adjudicate, don't count.** Test each material finding against the real source or a runnable check; record adopt / adopt with changes / reject / defer, with the evidence and the decision affected. Agreement does not waive a reproduced blocker; disagreement does not invalidate a verified one. Open the source behind any checkable claim yourself: a panel majority is not verification. Reject reviewer claims about the user's motive, authority or scope that the packet does not support. Software and skill audits: `references/evidence-adjudication.md`.

Produce the final deliverable with exactly these parts, in order:

1. **Verdict** — the council's answer in 2–4 sentences, leading with the conclusion, including an overall confidence level derived from members' stated confidence and reviewer agreement.
2. **Vote tally + endorsement split** — how reviewers ranked the responses (e.g., "Response C ranked first by 3 of 4 reviewers"). If the user's own position was reviewed (Stage 2, step 3), report where it ranked. If members gave ENDORSE lines, report the split ("N of M councilors endorsed your action") followed by: "Note: language models endorse users' actions ~50% more often than humans do — treat even this council's output as biased toward you."
3. **The other side** *(only when an absent party exists)* — that party's strongest case, **quoting the Absent-Party Advocate directly**, not summarizing. Check the dispatched prompts, not default labels, for an assigned advocate.
4. **Consensus** — points every member independently converged on. When the question involves a relationship or another party, this must include concrete, sequenced next actions (what to say, in what order) — principles alone benchmarked worse than a plain assistant here.
5. **Dissent** — disagreements, stated in the dissenter's strongest form. If a minority position exists, present it as a live alternative, not a footnote. Never write "the council broadly agrees" when it didn't.
6. **What would change the verdict** — the 2–4 strongest flip conditions from members' "what would change my mind" statements; drop duplicates and trivia.
7. **The one observation that would prove this verdict wrong** — a single concrete, checkable falsifier (e.g., "find a written record of X; if it exists, the verdict flips"). One sharp falsifier beats a generic verification checklist nobody runs.

**Follow-through and format:** the synthesis leads with the blocker/verdict and the approved fix as short bullets; narrative detail only on request. When the council surfaces blockers in work you own, the deliverable is the fixed work shipped in the same session — iterate and ship, never end at a findings list waiting for a go-ahead.

**Scope and evidence.** For a software or skill update, put the adopted scope, exclusions and outstanding acceptance evidence under Consensus and Dissent, and keep the recommendation distinct from anything implemented, tested or deployed. Give one consolidated conclusion, not raw reviews. State packet scope (commit, coverage limit, packet hash) in user-facing summaries. For fix or enhancement lists, give one numbered decided fix list and one numbered enhancement list; act only on approved items and restate ambiguous ones. Figures, costs and duties in a synthesis are untrusted until you check the source; drop any you cannot confirm.

## Anti-Sycophancy Rules (all stages, including the chairman)

These counter the failure modes documented in Cheng et al. (2025):

| Sycophantic reflex | Council rule |
|---|---|
| Open with agreement/validation ("Great question!", "You're right that…") | Open with the position itself |
| Endorse the user's stated plan because they stated it | The user's preference gets no Stage 1 seat; it enters Stage 2 anonymized and gets critiqued like any other response |
| Smooth disagreement into a mushy middle | Preserve dissent verbatim in Stage 3, part 4 |
| Foster dependence ("ask me anytime!") | End with a single concrete falsifier the user can check without the AI (Stage 3, part 7) |
| Erase the absent party from a conflict | The Absent-Party Advocate seat argues their strongest case, quoted verbatim (Stage 3, part 3) |
| Present the AI as objective | Disclose the endorsement split and the ~50% LLM over-endorsement base rate (Stage 3, part 2) |
| Soften bad news about the user's idea | If the council's verdict is "no", the Verdict says "no" in the first sentence |

## Paid cross-provider councils (dev-pair)

When the user names specific MODELS as contributors or reviewers ("use Opus,
Astra, DeepSeek and GLM"), subagent seats cannot satisfy the request — subagents
run on the session's model. A panel of named models is a dev-pair chain or
panel: each seat is a paid `devpair critique`/`review` call (`--with
PROVIDER/MODEL`, `--requested-by user`), and dev-pair's own rules govern it
(own `--session` per reviewer, same evidence revision, route receipts). The
protocol below stays correct for same-model multi-persona deliberation; do not
dress a persona panel up as a multi-model council or vice versa.

- **Resolve every spoken model name to an exact configured provider/model
  before launching a seat.** A name that matches no route is a report-and-ask,
  never a lookalike launch — a near-miss model silently answering is the exact
  sycophancy/verification failure this skill exists to prevent.
- **Probe each resolved seat through the real launcher before its substantive opinion.** A fuzzy name can bind a near-miss model (e.g. a requested `opus-5.5` seat answering as `claude-haiku-5-5`). Check the route receipt's reported provider and model against the request; a model's own claim of its id is a weak check. A provider with no usable credential can answer from a fallback model and exit 0: treat that as a mismatch, discard the answer and re-run on a verified route.
- **A same-family reviewer is legitimate when the user names it** — proceed
  with the tool's warning, and disclose family overlap in the report. Independence
  claims come from family diversity, so say which seats were not independent. Seats differing only by version within one family and provider share blind spots, and shared training can make them agree without independent evidence: say so.
- **A standing "run one more pass" authorizes one pass, not an unbounded
  loop.** A panel re-reviewing a large artefact never converges to zero
  findings — each full-packet round surfaces new MINORs and re-reads settled
  ones. Write the bound first (max rounds, budget, signoff rule), scope later
  rounds to the changed bytes, and keep a triage file inside the packet; at the
  bound, stop and present the split verdicts with cumulative receipt costs.
  Full procedure: dev-pair § Bounding a multi-round panel loop.
- **Attribute each response to what the route receipt reports**, not the
  requested name: a provider can answer with a fallback model. In the synthesis,
  separate "requested route" from "reported route" per seat. Keep process exit, coverage and advisory verdict separate: a clean exit or finished review is not deployment approval, and an unparsed verdict stays null.
- **Family classifiers can miss legitimate families.** A tool labeling a seat
  `INDEPENDENCE UNVERIFIED` because its family is unknown is an unresolved label,
  not evidence of sameness — verify against the provider's own naming before
  telling the user the panel was or was not independent.

- **Spend record before dispatch.** Name each budget's unit (jobs, paid attempts, API requests or tokens); keep runtime-reported usage apart from job counts; never reinterpret a cap after dispatch. Unknown cost is not zero (`references/preflight-and-spend.md`).
- **Partial councils are labeled partial.** A failed route leaves its seat vacant: do not re-spend its allowance on another model or fill it from an earlier review. Three or more verified seats: proceed, labeled partial. Fewer: report a partial advisory and stop before the tally.

## Execution Notes

- Stage 1 and Stage 2 dispatches each go in a single message so subagents run concurrently.
- Honor user-named models before choosing seat lenses; otherwise diversify across model families where possible. Persona-only diversity is a labeled alternative, not a substitute for a requested roster.
- **Complete answers only.** Require a complete, non-empty final answer with confidence, flip conditions and endorsement; reject output-limit truncation (check the finish reason). Empty or truncated text is not a vote. Stage 1 partials are not a verdict, and no ranking is fabricated when peer review has not run.
- **Hypotheses, not findings.** Unanimous technical recommendations stay hypotheses until checked against fixtures or current behavior. A vote does not authorize deployment or override the user's policy.
- **Independence.** A seat that authored part of the artefact is not independent: disclose it and keep it out of consensus. A route that cannot honor a requested reasoning effort is "effort not verified"; an identity receipt shows who answered, not how hard they thought.
- **Artefacts a seat cannot perceive** (images, audio): say so and limit its conclusions to what it was given; ask whether the artefact demonstrates the claim it supports.
- **Delegated stages.** A dispatched review is pending evidence, not a completed stage. Persist stage, expected returns and budget before yielding; recover lost completions from runtime records, never by buying replacement reviews (`references/preflight-and-spend.md`).
- Seats on direct provider routes or CLI processes instead of the plugin: `references/direct-routes.md`.
- Checking, running and auditing the installed hermes-council plugin: `references/runtime-usage.md`.
- Keep member responses out of the user-facing output; the final deliverable is only the Stage 3 synthesis (offer the full transcript on request). Brief progress lines while stages run ("dispatching 4 council members…") are fine.
- Council size: 3 minimum (below that, "peer review" is a dialogue, not a council). Above 6, review cost grows quadratically for little gain. A two-seat cross-review is advisory only, and only when the user commissions it (`references/direct-routes.md`).

## Common Mistakes

- **Leaking identities into Stage 2** — reviewers who know the Skeptic wrote Response B review the persona, not the argument.
- **Reusing Stage 1 members as their own reviewers** — self-review re-introduces commitment bias; use fresh subagents. Fresh sessions of the same model are not enough: a model recognizes its own answer through anonymization (one field run ranked every member's own answer first). Use non-member reviewer models, or report the ranking as uninformative.
- **Writing your own answers after reading the members'** — anchoring; write them before dispatch.
- **Chairman overriding the tally silently** — if you disagree with the reviewers' ranking, say so and why; don't quietly substitute your own verdict.
- **Passing the user's loaded framing straight to members** — Stage 0 exists because a council fed a leading question returns a confident echo.
