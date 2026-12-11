# Worked Examples — Feature-Led In, Benefit-Led Out

Three rewrites across different domains, all following the skill's procedure.
**Assume the user confirms the listed input facts, not any outcomes inferred
from them.** Each example shows the complete pair: the **publishable** form
(unmarked copy that stands on its own) and the **editorial** draft (the same
copy with live `[EVIDENCE NEEDED: …]` markers next to the open claims), plus
a kept/cut accounting so the gate's decisions are visible. The claim-gate
notes are doctrines, not exemptions — apply the gate to every line you
borrow.

## 1. Fitness service — RMR test (local service, consumer)

**Before (feature-led):**

> MetaMetrics now offers Resting Metabolic Rate testing using the CardioCoach
> CO2 analyzer. The 20-minute breath-analysis test measures VO2 and VCO2 to
> calculate resting energy expenditure with clinical-grade gas analysis.
> Book your RMR test today.

Why it fails: four features (analyzer name, test length, gas species,
"clinical-grade"), zero reader outcomes. "Book today" asks for action with
no reason.

**Facts available:** "20 minutes", breath analysis calculating resting
energy expenditure, "clinical-grade gas analysis". That is ALL the
before-copy supplies. An accuracy-vs-formula claim or a "why your diets
failed" causal story would need outcome evidence the brief does not give —
so the rewrite ships neither.

**After — publishable (default output):**

> If your past targets came from formulas, a 20-minute breath test
> estimates your resting energy use directly — no estimating equations.
> Use that estimate as the starting point when choosing your next target.
> Book a 20-minute RMR test to get an estimate of your resting energy use.

Claim-gate notes: "20 minutes" is a confirmed fact from the before-copy.
"Estimates your resting energy use directly" states measurement-vs-formula
without claiming measurement superiority — the result stays an ESTIMATE:
never "your body's real number", never "better than formulas". The dieter's
history is conditional ("If your past targets came from formulas"), never
asserted. The CTA promises only the estimate. The analyzer model and
VO2/VCO2 gas detail are CUT as nonessential for this reader; "clinical-
grade" is omitted — its meaning and basis are unconfirmed.

**Editorial draft (explicit marked form, on request):**

> If your past targets came from formulas, a 20-minute breath test
> estimates your resting energy use directly — no estimating equations.
> `[EVIDENCE NEEDED: what validation against a reference method supports
> an accuracy comparison with formula estimates?]` Use that estimate as
> the starting point when choosing your next target. Book a 20-minute RMR
> test to get an estimate of your resting energy use.

Kept/cut accounting:
- Kept: "20 minutes" (confirmed fact); estimation framing (direct from
  "calculate resting energy expenditure"); conditional dieter framing;
  estimate-only CTA.
- Cut: "the targets you were given were estimates — averages, not you"
  (asserted buyer history); "your body's real number" / "a target built on
  it" (an estimate is not a real number; fit is not established);
  "Book your RMR test this week" (unsourced urgency); accuracy superiority
  (editorial marker only); analyzer model and gas species (nonessential
  for this reader); "clinical-grade" (meaning and basis unconfirmed).

Dominant category for a repeat-dieter reader: **feeling** (a starting
point instead of self-blame), supported by effort.

## 2. B2B SaaS — audit-automation platform (CFO/finance-ops audience)

**Before (feature-led):**

> AuditFlow 3.0: continuous control monitoring, 200+ prebuilt connectors,
> ML-based anomaly detection, SOC 2 Type II certified, REST API, role-based
> access control. Request a demo.

Why it fails: a spec sheet. Each item is real value, but none is
translated; "request a demo" is unpaid work with no stated return.

**Facts available:** the six features, nothing else. "200+ connectors" is
a fact about the catalogue — NOT proof of rollout speed or integration
fit; "continuous" is a design property — NOT proof of event-time
reporting; "ML-based anomaly detection" is NOT proof of smaller
write-offs; "SOC 2 Type II certified" is an unconfirmed credential
wording; a REST API does not by itself establish audit-evidence export.

**After — publishable (default output):**

> If audit prep means spreadsheet archaeology, keep tabs on your monitored
> controls between scheduled reviews with AuditFlow. 200+ prebuilt
> connectors. Request a demo to see whether continuous monitoring fits
> your review process and which connectors support your stack.

Claim-gate notes: the buyer's status quo is conditional, never asserted.
"Keep tabs … between scheduled reviews" states the continuous-vs-periodic
design WITHOUT asserting event-time reporting — continuous monitoring
alone does not establish when exceptions surface, so "exceptions surface
when they occur" was CUT. "Audit evidence pulled straight from the system"
was CUT: a REST API alone does not establish evidence export. "200+" stays
a catalogue count; the demo CTA asks, and promises no coverage. SOC 2 is
CUT from the copy — the exact credential is unconfirmed; if the brief
confirms "SOC 2 Type II report", it ships as a factual trust note for a
CFO reader, never rhetoric.

**Editorial draft (explicit marked form, on request):**

> If audit prep means spreadsheet archaeology, keep tabs on your monitored
> controls between scheduled reviews with AuditFlow.
> `[EVIDENCE NEEDED: what share of comparable customers went live within
> the proposed timeframe, and when did measurement start?]`
> `[EVIDENCE NEEDED: which systems and versions in this prospect's stack
> are supported?]`
> 200+ prebuilt connectors. Request a demo to see whether continuous
> monitoring fits your review process and which connectors support your
> stack.

Kept/cut accounting:
- Kept: "200+ connectors" (confirmed catalogue fact); continuous-vs-
  periodic framing (direct from design, no timing claim); conditional
  archaeology framing; demo CTA that asks.
- Cut: "sampling once a quarter" (asserted reader practice); "exceptions
  surface when they occur" (event-time claim the design doesn't
  establish); "audit evidence pulled straight from the system" (export
  claim REST API alone doesn't establish); "your stack is probably covered
  already" (integration fit — hedging doesn't rescue it); "live in weeks,
  not quarters" (rollout promise); "See your first monitored control
  before the demo ends" (demo-time result); SOC 2 (credential wording
  unconfirmed — restore as trust note only if the brief confirms it);
  ML anomaly detection and RBAC (no established reader payoff — cut
  features, not kept benefits).

Dominant category for a CFO: **risk** (visibility between reviews),
supported by money and time.

## 3. E-commerce product — cordless drill (retail bullet rewrite)

**Before (feature-led bullets):**

> - 18V brushless motor
> - 2-speed gearbox, 13mm keyless chuck
> - 45-minute fast charge
> - 2.1kg with battery

**After — publishable (default output):**

> - Swap bits without hunting for the chuck key *(13mm keyless chuck)*
> - No motor brushes to replace *(18V brushless motor)*
> - Check the listed 45-minute charge time against your work breaks; the
>   drill weighs 2.1 kg with the battery *(45-min fast charge, 2.1 kg)*

Claim-gate notes: every italic spec is a confirmed fact, qualifier intact.
"Swap bits without hunting for the chuck key" is the direct implication of
keyless. "No motor brushes to replace" is the direct implication of
brushless — "more of every charge doing work" was NOT shipped: efficiency
does not establish measured runtime, torque quality, precision or lighter
overhead work. The charge-time bullet keeps the 45-minute fact and hands
the comparison to the reader — no cold-coffee claim, no all-day bound, no
less-weight-held-overhead inference. The 2-speed gearbox is CUT: the input
supports two settings but no distinct buyer payoff (the torque/precision
line was rhetoric the spec doesn't substantiate).

**Editorial draft (explicit marked form, on request):**

> - Swap bits without hunting for the chuck key *(13mm keyless chuck)*
> - No motor brushes to replace *(18V brushless motor)*
> - `[EVIDENCE NEEDED: how many screws per charge were measured, and with
>   which battery, fasteners and material?]` Check the listed 45-minute
>   charge time against your work breaks; the drill weighs 2.1 kg with
>   the battery *(45-min fast charge, 2.1 kg)*

Kept/cut accounting:
- Kept: all four specs with qualifiers; chuck-key convenience (direct);
  no-brushes-to-replace (direct); charge time handed to the reader (fact
  + reader arithmetic); weight stated as fact.
- Cut: whole-deck runtime (invented job size); coffee-cold comparison
  (unsupported time bound); all-day overhead fatigue relief (invented
  duration + outcome promise); "more of every charge doing work"
  (efficiency-to-runtime inference); torque/precision gear claims
  (rhetoric the spec doesn't substantiate); "less weight held overhead"
  (use-case inference); screws-per-charge headline (gated — editorial
  marker only); trade-buyer battery cost-per-year (lead with it only if
  it matters to that buyer AND the brief supports the claim).

Chain pattern: spec stays in the italic evidence slot, the benefit leads
the bullet. Dominant category for a consumer DIY buyer: **effort** (get
the job done, no key-hunting).
