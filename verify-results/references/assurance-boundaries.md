# Auditing checkers and assurance boundaries

Use this recipe when reviewing a validation helper, readiness gate, compliance
check or verification skill. The question is what it establishes, not whether
its output looks reassuring.

## 1. Name the guarantee before testing

Separate the layers: procedural instruction, record-format lint, evidence
provenance, execution of a particular check, and acceptance of the delivered
system. A self-written verification record establishes none of the later layers
by itself. Match severity to the declared contract and relied-upon requirements;
do not demand a universal truth detector from a bounded format linter.

Compare published files and manifests with captured installed helpers before
attributing capabilities to a release. Label local prototypes and selected
review slices explicitly; packaging consistency is not behavioural proof.

## 2. Pair every counterexample with a legitimate control

Exercise the actual CLI against scratch inputs after reading its source. Keep
input bytes, exact arguments, exit status, stdout/stderr and parsed findings.

- If a filled record is required, test empty values and real placeholders as
  well as a correctly filled record. Legitimate uncertainty labels must not be
  mistaken for placeholders merely because they use brackets.
- If readiness is guarded, test an affirmative readiness claim beside an
  explicitly unverified required path. Pair it with genuine non-readiness and
  harmless documented assumptions; do not equate every non-empty limitation
  with a load-bearing failure.
- If quoting or negation changes parsing, test both a genuine quoted example
  and an ordinary claim using the same syntax. Inspect rendered meaning before
  labelling a Markdown quotation an exploit.
- If a language or script policy is present, test allowed names, quotations and
  requested languages alongside actual policy violations. Character-set checks
  do not establish language, locale, factual correctness or safety.

Treat these as observed scenarios, not a passing regression suite. Record a
false positive separately from a missed violation; tightening one must not
silently worsen the other.

## 3. Test each input and output boundary

Exercise the supported representations: plain text, HTML, Markdown indentation
and fences, declared encodings and native output pipes. Require an explicit
unsupported/not-evaluated result for inputs the tool cannot inspect; silent
replacement decoding is not document verification.

Distinguish a component scan from full delivery acceptance. Supplying only an
artefact must not imply that an accompanying response, required runtime path or
external effect was checked. A parseable rejection and a crash can share an exit
code: inspect structured findings and stderr before counting either as a guard
success. Test inherited Windows pipe encoding separately from UTF-8 mode.

## 4. Bind evidence to the final deliverable

Check whether receipts identify source revision, exact input hashes, checks run
and remaining scope. A path-only log cannot distinguish a verified file from a
later rewrite. Rebuild from source and rerun affected checks after critique or
style edits; prior results do not transfer automatically to changed bytes.

Test required receipt-write failure explicitly. Best-effort telemetry may remain
non-blocking when documented, but it must not be advertised as guaranteed audit
proof. Verify client-facing placement separately from the operator's internal
verification record.

## 5. Adjudicate before changing the product

Resolve every material reviewer claim against the real implementation or a
controlled probe. Test packaging assertions through the actual installer path
with explicit offline fixtures when possible; do not assume that a direct-file
installer always drops, or always includes, supporting files. An offline fixture
proves that code path, not a successful live installation.

Return adopt / adopt with changes / reject / defer, the evidence and the decision
affected. Keep policy preferences separate from reproduced bugs. State which
checks remain unrun, and do not describe a proposed fix as implemented or a
reviewed candidate as deployed.
