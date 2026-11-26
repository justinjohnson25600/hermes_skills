# Adjudicating software and skill-review evidence

Use this recipe when council members review a checker, a skill, an installation contract or a proposed release. Rank arguments as the council protocol requires, but decide individual findings against observable behavior rather than vote totals.

## Procedure

1. **State the contract before assigning an expected result.** Identify the promised property, supported inputs and platforms, required checks, and the outward action being authorized. Separate detecting text, establishing that a command ran, and establishing that the result is safe or correct.
2. **Read the exact fixture and its assertion.** Resolve names such as `wanted_block` from their definition and comparison, not from the scenario title. Keep the actual value: a test that expects rejection of a false alarm does not endorse the alarm. Count scenarios programmatically, and keep scenarios, assertions and platform runs distinct.
3. **Reproduce the smallest counterexample with a valid control.** Record the input, the expected behavior under the declared contract, the actual output or exit status, and the decision affected. Exercise the real entry point for CLI or installation claims; a function-level probe proves only the narrower path. Keep generated evidence outside the frozen review packet.
4. **Interpret the delivered representation.** When a finding depends on Markdown visibility, inspect the target renderer or a stated compatible parser. An unclosed fence can remain code, and indented text inside a list can be ordinary prose. A raw string match alone does not establish what the reader is told.
5. **Validate each proposed remedy separately.** A reproduced bug does not make its suggested fix correct. Pair each tightening with a legitimate example it must still accept, and identify any safety, portability or ownership gate the remedy might remove.
6. **Record a ruling and a bounded claim.** Use adopt, adopt with changes, reject or defer. Cite the source or probe, name the release or delivery decision it changes, and say whether the observation came before or after peer dispatch.

## Distinctions that change the decision

| Observation | Ruling |
|---|---|
| A readiness detector passes a result whose essential check is unresolved | Reject the readiness guarantee for that path. Require the missing evidence, or hold the affected outward action. A parseable footer is not readiness. |
| A placeholder detector rejects an explicitly required uncertainty label | Fix the distinction between unfilled placeholders and declared uncertainty. Do not remove the disclosure to make the check pass. |
| A quoted example contains a strong claim | Establish whether it is an example or the delivered claim before calling it a false negative. Test a real visible claim separately. |
| A text-only helper cannot prove that verification happened | Limit that helper's guarantee. Do not infer that receipts or final-byte binding are impossible in a future design. |
| A legacy document loads but fails the current authoring validator | Report loading compatibility and new-authoring acceptance separately. Test the intended mode and inspect the indexed trigger. |
| A host-specific procedure includes concurrent-edit preservation, independent index or package checks, or exact-byte readback | Extract the portable acceptance invariant and leave out the environment-specific recipe. |
| A procedure says to deliver when a check cannot run | Separate non-load-bearing residue from an unresolved essential or unsafe condition. Hold the affected outward action and continue unrelated safe work. |
| A proposed advisory linter always returns success | Separate advisory findings from invalid input and internal failure before accepting the exit contract. Silence must not hide a broken check. |

## Closeout

Keep an observed defect separate from an untested repair, and a member's shared headline recommendation separate from the chairman's corrections to its reasoning. Report a limited negative finding as limited: the failure of one captured implementation does not prove that all mechanical evidence is futile. Conversely, a feasible future design does not qualify the implementation under review.
