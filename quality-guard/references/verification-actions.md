# Verification actions — extended mapping and edge cases

Read this when the SKILL.md table doesn't cleanly cover the situation.

## Mixed-tier documents

A document can contain tiers side by side — e.g. a blog post (Tier 2) embedding a dosage claim (Tier 3). The strictest tier present governs the claims it applies to, not the whole document: verify the dosage via medical-research-engine; the surrounding prose only needs the Tier 2 claims check. The footer covers the whole deliverable.

## Code that cannot fully run in the sandbox

Common in real stacks: application code needing a hosted database, mail through a live SMTP config, browser-dependent behaviour.

- Run everything that *can* run: syntax (`php -l` for PHP, `python -m py_compile` for Python), static analysis, unit-testable logic extracted and executed, `composer.json`/`package.json`/`pyproject.toml` dependency sanity.
- For the remainder, state precisely what was and wasn't executed in the footer: "syntax-checked and logic unit-tested locally; SMTP path untested — requires live mail config."
- Never present partial checks as end-to-end verification. Name the executed layer and the remaining gate separately; Justin may deploy what the response appears to approve.

## Cross-process helper programs

Use this recipe when a tested controller launches embedded source or a helper script:

1. Load the exact shipped helper bytes or source constant, not a rewritten test equivalent. Restore temporary changes to argv, stdout, import paths and module bindings after the test.
2. Intercept only the native exchange or other external effect. Capture the request and return explicitly labelled unit-test input; do not mock the whole subprocess and then claim the helper ran.
3. Execute the helper with representative positional data and capture its actual stdout. For a newline-framed JSON protocol, check both the request bytes and the output terminator; an extra source-string escaping layer can turn a newline into two literal characters.

```python
import json

assert request.endswith(bytes([10]))
assert not request.endswith(bytes([92, 110]))
payload, end = json.JSONDecoder().raw_decode(stdout)
assert stdout[end:] == chr(10)
```

4. Add malformed/refused replies and precision-boundary inputs. Exercise the helper's own identity comparison rather than assuming it shares the controller's implementation; duplicated code can introduce a wider tolerance.
5. Mutate framing or identity evidence and confirm the test rejects it. A source-text search for an API name, or an assertion containing an unconditional true branch, proves no behaviour.
6. Run the actual adapter in an authorised disposable native fixture. Keep this verdict separate from the intercepted-helper test; the latter establishes executable protocol behaviour, not real peer control or successful recovery.

## Test-run adjudication

Use these when a test run's green is being trusted as evidence, not merely observed:

1. **Match native unittest identities independently of status-line layout.** Parse the anchored method or qualified-name header without requiring a same-line ellipsis: a test description can put the status on a later line. Reconcile the exact identity set as well as runner counts. Falsify missing and unexpected headers, and retain an unrelated multiline-description positive; do not weaken the expected inventory to accommodate a parser's false omissions.
2. **Reconcile count floors from the last measured complete baseline.** Add every intervening net test addition, including reused fixture tests, rather than adding only the newest patch to a stale floor. Audit removed or renamed contracts explicitly and compare actual per-leg counts against the frozen inventory. Then audit the completed run itself as a delta against that measured baseline: attribute every passing-count rise to named net test additions, and require every other leg's passing count, skip count and exclusion set to be unchanged, before the run is treated as covering them.
3. **Adjudicate a completed background suite run from its native receipt, not the wrapper.** A completion notification or wrapper exit proves only that the driver finished. Qualification is decided against the run's own receipt: exact frozen head, canonical and non-partial flags, the expected leg set compared as a set against the frozen suite inventory — an all-green list missing expected legs is a skipped-checks pass, not coverage — zero failed or errored cases, every per-leg passing count at or above its frozen floor, and the floor hash plus runner blob/hash matching the frozen source. Report subtests and skips exactly as the runner counted them, separately, without letting them dilute pass counts.
4. **Attribute an executor run to a model from recorded identity.** Read the run's own result record and session store for the model that actually answered before attributing outcomes to a named model; an exit status alone accepts a silently substituted or duplicated run as that executor's work.
5. **Reconcile duplicate completion callbacks before acting.** A late notification for a run already adjudicated is checked against the stored receipt — head, expected leg set, counts. An identical outcome is recorded as a late confirmation and triggers no action: no rerun, no fresh review or compute allowance, no widening of accepted scope, and no revival of previously preserved failures or interruptions. Relaunch only when no completed on-disk result exists.
6. **Check the effective scratch namespace before parallel test runs.** A suite's per-leg environment can override the outer runner's unique temp directory with one fixed path. A cleanup assertion that compares every matching temporary child before/after can then count another live run's files as its own leak. Reproduce the shared-directory failure and the private-directory pass, preserve the failed runs, and serialise affected suites until per-test or per-run confinement is fixed. A standalone pass alone does not establish a flake or repair.

## Durable stores and acknowledgements

1. **Prove a write's postcondition, not merely absence of an exception.** Inject an ignored/no-op SQL update (such as a fixture trigger using `RAISE(IGNORE)`) and a success-shaped helper return without a row change, as well as a raised failure. Read the intended state back inside the same transaction before acknowledging or removing its guard; otherwise a command can report success and make later evidence falsely verify the untouched claim.
2. **Read back authoritative inserts as well as updates.** Verify the entire promised row set after an `INSERT OR IGNORE`, including provenance links, acknowledgements and closure records. Exercise all-row and partial-row `RAISE(IGNORE)` fixtures; any missing member must refuse success and roll back the whole action while preserving existing history. SQL not throwing, or one row landing, does not prove a multi-record promise was kept.
3. **Check every authoritative store before closing a shared notice.** Reproduce a row-backed version resolving while a different version remains only in a durable spool or journal. Its pending notice must survive repeated synchronisation. Zero database rows do not prove that all durable pending work is resolved.
4. **Prove acknowledgement separately from closure.** Bind an actual owner action to the exact immutable version it acknowledged. A closed notice, observation-membership row or earlier timestamp is not that proof; automatic resolution and clock rollback can otherwise silently suppress a different version. Falsify legacy records without version provenance and retain bounded uncertainty rather than inventing historical acknowledgement.
5. **Bind acknowledgement to the relevant notice generation.** Identical immutable bytes can acquire a genuinely fresh failure notice. An older acknowledgement must not silently close that generation; a new explicit acknowledgement must quiet it, while ordinary repeated observations must not create spurious generations.

## Branding assets and theme variants

Use this sequence for product-default logos and other identity assets; reuse the existing resolver and guarded QA harness rather than redesigning the application for an asset correction.

1. **Resolve authority and scope.** Identify the operator-approved master for each supplied theme and inventory the requested surfaces: sign-in, header, mobile menu, settings preview and restore-default. Treat favicons and standalone marks as separate assets; do not silently crop a full wordmark into a new icon or claim those surfaces changed when they did not.
2. **Inspect the original before copying.** View it with an image-analysis tool, inspect dimensions/format/alpha with an image library, and independently record the approved master's SHA-256. Preserve the original bytes when no transformation was requested; display scaling does not require re-encoding. For multi-resolution icons, derive frames from the approved standalone symbol, not the wordmark. Read back the archive, check every frame's dimensions and alpha, and render the icons against the intended backgrounds at practical sizes; decoding a single frame does not verify the file's whole directory. If transformation is authorised, retain the master and distinguish the derivative's hash from it.
3. **Separate trusted defaults from client uploads.** Install operator-approved product artwork through the static-asset path. Do not weaken customer-upload size/type limits merely because the trusted master exceeds them, and do not route a default correction through a client-logo reset that would overwrite an installation's choice.
4. **Reproduce the wrong identity before fixing it.** Add a failing check for the rendered default's referenced file and approved content hash, plus the backing needed for readable text. Derive the expected hash from the approved input, not from the deployed file under test; otherwise a substituted image can validate itself.
5. **Ship the right file type and source membership.** Keep extension, bytes and served MIME consistent. Where generated vendor directories are ignored, add only the precise product-asset exception and verify it is staged. Retire only the exact superseded product file after checking its ownership/current bytes; leave client storage and unrelated assets untouched.
6. **Run verification in a non-racing order.** Format and freeze the small source patch, run the maintained backend suite on its acknowledged disposable target, then run real-browser branding fixtures. Serialise backend and UI runs when they share a test database, because UI seeding changes the backend's starting state. If an earlier UI run committed fixture users or audit events, restore the known backend fixture before testing again: dry-run and independently validate the exact disposable database/account/datadir, then reset only that acknowledged target. Retain the original failure evidence; do not weaken absolute audit or no-mutation assertions to accommodate leftover fixtures. Reuse existing private fixture/configuration paths; keep their contents out of source and reports.
7. **Check the real HTTP and theme boundaries.** Fetch the URL referenced by the rendered image; assert success, image MIME and approved payload hash rather than trusting the filename. Inspect light mode, persisted dark mode, mobile layout, client upload/background controls and restore-default. Exercise the actual restricted roles on overview, lists and detail pages before relying on a broader-permission settings fixture. After the frontend mounts, verify the required stylesheet is attached to the real document head: a shared template component's first guarded include can land inside an inert template block, while a settings slot accidentally loads the same asset correctly. Include closed/open mobile drawers and reloads. Reload into the persisted theme before measuring computed contrast: an intermediate colour transition can produce a false pass. When a theme-specific master is missing, verify the readable fallback without inventing the absent artwork.
8. **Read back the active target and report the exact scope.** Confirm the served logo after the source change, retain a clean rollback revision, and separate completed identity correction from pending theme assets or unmodified icons. Preserve the required footer and verify that changing one installation's client logo did not alter another.

## Shared settings and token persistence

1. Load two independent snapshots, change the newer snapshot, then attempt a save through the older one; assert preservation of additions, deletions, selections and rotated credentials, not just successful decryption.
2. Protect the complete read–modify–write transaction with a lock or revision compare-and-swap; a lock around individual Load and Save calls does not prevent a stale snapshot overwriting current data.
3. Persist asynchronous refresh results by merging token fields into the latest unchanged account identity/configuration and unchanged token baseline; never save an entire stale review-window settings object after a request finishes.
4. Advance the caller's revision only when its configuration snapshot remains current; adopting a newer revision without adopting its configuration defeats stale-write protection.

## Installation and publication failure paths

1. Snapshot the dedicated registration and verify its disabled state **before** changing its target; an enabled previous registration can otherwise load an unverified replacement after an intermediate failure.
2. Verify the isolated loader/ABI gate before enabling, and inject failures after each registration stage. Restore prior values on failure, read them back, and keep startup disabled until a known-good activation is verified.
3. Create registry keys only when absent; recreating a PowerShell registry key with `New-Item -Force` can erase previously written values. For native `RegistryKey.SetValue` rollback, open an explicitly writable key and dispose it; a provider `Get-Item` handle is not evidence of write access.
4. Stage an exact file allow-list in a fresh directory, create an archive at a unique temporary name on the destination volume, read back exact membership and reject missing, duplicate or unlisted entries, then publish atomically. Remove failed temporary archives/stages without deleting a prior valid publication.
5. Exercise dirty-stage markers, actual corrupted archives and a locked publication destination; assert both rejection and absence of a newly published bad archive. Check archive payload hashes against the live-tested binaries.
6. Inspect the Git index independently with `git diff --cached --name-only -z` and `git diff --cached --check`; positive-list packaging does not stop a broad `git add` from staging retained test data. Add ignore-rule regressions for retained build directories and encrypted stores, including a negative assertion that intended source assets remain trackable.

## Frozen binaries and rebuilding verification

1. Record the tested release hashes and relevant source/build inputs before deployment; a non-deterministic compiler can produce different bytes from unchanged source.
2. Keep verification outputs separate from the frozen candidate where the build supports it. When an existing verification command overwrites the candidate, snapshot its bytes and inputs first, run the checks, prove the inputs stayed unchanged, restore the frozen bytes, then hash-verify equality with the installation and archive.
3. Refuse restoration of an earlier binary after relevant source/build inputs change; rebuild and verify a new candidate instead. Report source-level test results separately from exact installed-binary acceptance.

## UI services and other transient servers

A local web UI or API server is "running" only after a fresh-process probe. Launch on a scratch or ephemeral port — probing the default port can collide with a resident instance, and the probe then inherits the resident's health as its own. Read the bound URL from the process's own stdout (a launcher may rebind; the printed URL is what a user follows), fetch its config or health endpoint from that URL — a live process alone proves nothing — and terminate it via the process handle afterwards.

## Uncached formatter verification

- Verify formatters with a fresh supported cache file outside the source tree, recording the same executable, working directory, configuration and target path. A cached relative-path pass can disagree with an independent absolute-path check on unchanged bytes; retain both results and investigate before claiming clean style.
- For a formatter-only repair, compare language token streams before and afterwards with whitespace and comments excluded, then require repeated fresh-cache checks to pass. Keep the factual changelog update scoped, freeze the new commit and rerun byte-bound release checks; a prior source hash no longer identifies a reformatted verifier.

## Stack-specific verification shortcuts

- **Laravel / Filament / Pest / Tailwind / Alpine.js** — versions move quickly; use an enabled documentation MCP when available, otherwise retrieve current official docs with `web_extract`. Confirm the returned content actually contains the contract being cited; a page title or navigation-only extraction is not API evidence. Never use memory alone for config keys, method signatures or breaking changes.
- **Thinly documented platforms** (hosting/control panels, self-managed servers) — documentation is thin and version-dependent. If a claim rests on platform-specific behaviour that can't be verified, flag it and recommend an empirical test on the server rather than asserting.
- **Database dialects** — verify dialect-specific SQL against the right engine (PostgreSQL vs MySQL vs SQLite); don't assume another engine's semantics carry over.

## Claims sourced from Justin's own prior work

A figure from an earlier Theorem report, a config from a past conversation, a decision recorded in memory: these count as user-supplied material (top of the evidence order) **only if actually re-read in this session**. A remembered version of Justin's own data is still a memory, and memories drift. If it can't be retrieved, mark it `[ASSUMPTION]`.

## When search results conflict

Two sources disagreeing is information, not noise. Prefer primary over secondary, newer over older for anything versioned, and say the disagreement exists rather than silently picking a side. A one-line "sources conflict on X; going with Y because Z" in the deliverable outranks fake certainty.

## What does NOT need verification

Don't burn tool calls on: stable fundamentals (how HTTP works, SQL join semantics), arithmetic the sandbox can confirm in one line, matters of judgement or style, or claims Justin supplied this session and that were read directly. Over-verification is its own failure mode — it adds latency and noise without adding truth.
