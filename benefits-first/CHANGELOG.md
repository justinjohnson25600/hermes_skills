# Changelog

All notable changes to benefits-first. Semver; every published change bumps
the patch number.

## 0.0.4 — 2026-12-11

Fold of jj-amd's honed 0.0.1 copy (owner-approved contribute): facts the
user states in conversation are usable with attribution — attribute to the
statement, request the written source, never present as brief-traced,
never silently drop a user-given fact. Woven into the facts rule, the
step-5 gate line, and both accounting lines. Unchanged: promises still
need outcome evidence (the honing predates and does not relax the 0.0.3
precedence/confirmation rules). One version bump covers the fold + the
0.0.3 fleet-repair release; no other content changes.

## 0.0.3 — 2026-12-11

Sol round-3 recheck of the implemented 0.0.2 (followup on its own session,
receipt verified): the examples still taught unsupported inference. Changes:

- Facts rule tightened: a pasted draft is NOT confirmation on its own —
  confirm with the user or treat its numbers as unconfirmed; user
  confirmation of a draft never substantiates an outcome.
- Direct-implication boundary: only what follows from the stated feature
  without assumptions about this product's performance or the buyer's
  circumstances ("brushless" → "no motor brushes to replace" is direct;
  "more work per charge" is not).
- Precedence rule: if a reasonable reader would infer performance,
  causality, comparison or fit, the PROMISE rule applies before the
  rhetoric rule — rhetoric wording never rescues a gated promise.
- Marker resolution: publishable copy from a marked draft resolves each
  underlying assertion (support, removal, supported replacement) — never
  removes only the marker; "softening" must change the underlying claim.
- All three worked examples rebuilt on confirmed-facts-only: RMR ships an
  ESTIMATE (no "real number", no measurement claim, analyzer/gas-species
  cut, "clinical-grade" omitted as unconfirmed); AuditFlow drops the
  event-time and evidence-export inferences (continuous monitoring and
  REST API alone establish neither), SOC 2 cut as unconfirmed credential
  wording; drill keeps only direct implications (gearbox cut, charge time
  handed to the reader, no "more work per charge").
- Gate reapplied to finished copy before the audit is reported; voice
  check rewritten (second person only where it fits the brand voice);
  unsupported maxim ("outsells five specs") dropped; `fab` tag →
  `feature-benefit`; README "oldest rule" → "a familiar rule"; install
  section documents inspect-then-copy; provenance wording qualified.

## 0.0.2 — 2026-12-11

Kimi-k3 and DeepSeek-v4-pro supplied advisory reviews of 0.0.1.
gpt-6.2-sol xhigh was the final decider, all via dev-pair. The release
recheck used staged text; citations were verified against the repo tree.
Qwen4-max remains pending; its first attempt was excluded on route-receipt
mismatch (a fallback model answered). Do not read these receipts as
verified independence, parallelism or checkout-wide citation proof. Changes:

- Claim gate rewritten per-assertion: bounds and time claims are gated WITH
  or WITHOUT digits; hedging never demotes a gated promise; mechanism
  sentences and buyer history need sources; facts need an identified source
  (repetition is not substantiation).
- Output modes made explicit: publishable (default, unmarked, claims
  resolved) vs editorial (markers on explicit request); markers never ship.
- Why-now doctrine: CTA urgency/scarcity only on a sourced constraint —
  the 0.0.1 "book this week" added unsourced urgency.
- Name-the-reader step added (the "who" of the 5W question; "where" stays
  out of scope as channel strategy).
- All three worked examples rebuilt: complete editorial/publishable pairs
  with kept/cut accounting; asserted buyer history replaced with
  conditional framing; demo-time promise, coffee-cold comparison, whole-
  deck/all-day bounds and integration-fit hedge cut; drill bullets now
  lead with direct feature implications; SOC 2 kept as a CFO trust note.
- Diagnostic asks fenced (audit first, offer the rewrite); brand-voice
  preservation clause; regulated-claims flag for qualified review;
  multi-section dominant-benefit consistency check; certifications
  doctrine (decision-critical credentials stay as facts).
- related_skills: quality-guard dropped, dev-pair documented as a
  user-authorised extra call; README install hardened (no piping an
  installer from a mutable branch into an interpreter).

## 0.0.1 — 2026-12-10

Initial release. The skill turns feature-led marketing copy into benefit-led
copy: FAB/FABE chaining with a landing test that kills pseudo-benefits, a
dominant-benefit-per-audience selection step, an evidence rule that ships
`[EVIDENCE NEEDED]` gap markers instead of invented proof, a red-flag audit
the model must show in its reply, and worked before/after rewrites across
three domains (local service, B2B SaaS, e-commerce bullets) in
`references/examples.md`.

Provenance: drafted against a same-family design critique (GLM-5.3-flash,
nine-question artifact review — trigger vocabulary, guard falsification,
YAML description quoting all came from it), then independently reviewed
cross-family (GPT-6.2-Sol, xhigh reasoning, via dev-pair) before release.
Sol's review produced the claim gate: the first draft rejected invented
numbers but still turned supplied specs into unsupported outcome promises;
the editorial-marker-vs-publishable-softening distinction is that finding,
verified against the repo text before adoption. See git history for the
review round.
