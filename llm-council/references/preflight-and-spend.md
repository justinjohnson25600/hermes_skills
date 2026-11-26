# Preflight, spend and delegated stages

Run this before any paid dispatch: a seat that calls a paid model, or a tool-using reviewer job.

## Preflight

1. **Resolve** each named model to one exact provider and model id, using the runtime's own help or static configuration checks first. A credential record, a catalog entry and a successful credential lookup are not a model response. Never print credential values, and never ask for keys in chat.
2. **Prefer** the provider the user actually uses over an aggregator route. A rolling alias (a vendor's "-flash"-style name) counts as the requested version only once the vendor's own documentation ties it to that version.
3. **Probe** each seat once: a tiny prompt through the real launcher path, reading the provider and model from the usage or route receipt, not from the answer text. A static check does not authorize an extra paid probe.
4. **Freeze** the source revision and an evidence manifest shared by all initial members. Check actual packet coverage before spending: complete coverage means the declared packet was included, not that every deployment or past use was surveyed.
5. **Record** before launch: the user's authority, initial-opinion calls, fresh-review calls, permitted corrective retries, any externally called chairman, and attempts consumed. Give each member and each fresh reviewer its own session.
6. **Keep the roster.** If a route cannot be established, report the unresolved seat and the specific unblock. Do not substitute a model, reuse an earlier opinion as a fresh seat, or describe a smaller panel as the requested council.
7. **Read identity from receipts.** Each result's reported provider, model, session or run id, and coverage receipt is the evidence; a requested-model banner is not. Report unknown or mismatched identity explicitly. Receipt identity is runtime-reported, not cryptographic proof of the upstream model.

## Spend record

- Name each budget's unit: launched jobs, paid attempts, API requests or tokens. A tool-using reviewer job can make several API requests, so keep runtime-reported request and token counts apart from job counts. Never reinterpret a cap after dispatch.
- Keep failed generations and retries in the record.
- Unknown cost is not zero. Sum the known costs, mark attempts with missing prices, and do not present a partial subtotal as a total.

## Seat output

- A seat's final answer must be complete and non-empty, with its confidence, flip conditions and endorsement. Check the finish or stop reason and reject output-limit truncation; reasoning models can spend the budget before the answer finishes.
- Allow one bounded retry with a justified larger budget, and keep the failed attempt. Never present hidden reasoning in place of the answer.
- Stage 1 partials can be kept for recovery but are not a verdict. Do not fabricate a ranking or consensus when peer review has not run.

## Delegated stages

- Before yielding, persist: the current stage, the expected number of returns, the delegation handles, the evidence manifest, the consumed budget and the remaining closeout steps.
- A dispatched review is pending evidence, not a completed stage. Use the wait for independent source checks, labeled provisional. Do not buy extra opinions to fill it.
- On each return, validate the result and resume. Clear the waiting dependency only once the required results have arrived.
- If completion messages are lost, establish completion from the runtime's delegation status and recover each finished child's final output read-only from the runtime's records. Validate and tally the recovered output. Never poll a running child's transcript to decide it has finished.
