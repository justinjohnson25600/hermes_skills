# Check discipline

The specific checks that keep a verdict honest, moved out of SKILL.md. Read this
before checking numbers, evidence files, captures, word-limited output, or a fix round.

- **Settle pixel-decidable and derived claims by computation.** Overlap, mark position, asset identity and text presence can be checked on the image data; a single vision read is a hypothesis. Derived figures (counts, ranges, timings, percentages) were computed once and are where errors hide: re-run each against the raw source and quote the output. A result implying an implausible ratio against its own inputs usually means a transposed input.
- **Check the exact evidence the claim cites.** Parse the local XML, JSON, CSV or database file a claim names and filter for the subject. Zero matching records prove only that they are absent from that file, not silence or inactivity. Grep a filed capture's text (not the live page) for consent banners and confirm the key figures survived.
- **Word limits keep the six passes.** If the user sets a strict word limit or asks for findings-only output, compress each pass to its essential finding, or `None.`, and keep the severity labels. Make any requested verdict line the exact final line.
- **Fix rounds are symmetric.** A rule change that removes a false positive can add a false negative. After a fix, re-run both directions of the defect evidence: false cases must still fail, known-good cases must still pass.
- **Keep the failing state.** Run an active probe only while the environment that produced the anomaly is still alive, and persist the failing case's verdict, inputs and tool output in an artefact that survives teardown. Stopping the run that shows the fault destroys the chance to reproduce it.
- **Grep the normalised form too.** When a hyphen or dash difference would change a match, search both forms: a plain sweep misses `carbon-dioxide` when the banned list says `carbon dioxide`.
