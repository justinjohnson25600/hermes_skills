# Blue Sky examples

Everything below is hypothetical: invented walk-throughs of the method, not reports of real teams, tools, measurements or experiments, and nothing here was run. They show how to audit routes, not answers to copy. Several resemble cases in references/evaluation.md, so measuring on those cases tests application of a taught example, not generalisation. Novelty is not merit: a conventional route that passes the audit beats a clever one that does not. No example grants authority, proves privacy or compliance, authorises paid action or credential use, or guarantees how any model behaves.

## Hypothetical example: sharing a skill with no new writing

**The ask.** A volunteer bicycle workshop wants every bench volunteer to set brake pads correctly. The owner, who coordinates the workshop, sets the constraint: no new written or recorded material for this effort, by anyone, owner included, and nothing paid for. Existing material may be used. The assistant may read what it is given and propose; it may not contact, schedule or buy anything.

**Outcome first.** The outcome is a change in people, not a document: each bench volunteer can set pad gap and alignment unaided. Treating the outcome as a one-page brake guide assumes a new artefact and pulls someone into writing it. Ceiling assumption: training needs a written reference. It falls if people, practice, the bench itself or existing material can carry the skill.

**Candidate routes and knock-out.** A changes the carrier to people and practice: an experienced volunteer demonstrates at the existing Saturday huddle and each learner shows back pad gap and alignment until correct. A is one complete candidate, not an observed success. B changes the environment: a spacer cut from existing offcut stock helps set the gap but does not establish alignment or unaided competence. C uses the manufacturer's manual already on the shelf; every volunteer's ability to learn both tasks from it is unknown. Knock-out: without A, B and C have not been shown to deliver the whole outcome. B and C are partial supports, not three independent routes. This is an honest shortfall, not a passed three-route target. They fail differently: A on turnover or incomplete training, B on fit and its missing alignment step, C on unread or inapplicable instructions. A is not ranked lower for being conventional.

**Every act, every actor.** Every actor counts: the owner, volunteers, proxies and tools.

- Setup: the owner announces the session aloud at the huddle. A sign-up sheet, a new rota entry, a group message, or an invite drafted by a tool or by a volunteer just this once is new written material; done by a proxy, it is the same act.
- Work: demonstrations and show-backs happen live and unrecorded, with no phone video, even one kept only by the trainer.
- Review: the owner watches each show-back. A sign-off log or checklist would be new writing, so none is kept.
- Experiment and fallback: proposed below, and each must pass this same test.
- The assistant: proposes only; sends, schedules and buys nothing. The paid gauge is held: purchasing it changes the 'nothing paid for' condition for any actor. It is not a permitted fallback under this ask. Only a separately authorised changed task could consider it; no suggestion grants payment or credential permission.

**Ruling request.** Is a scratched mark showing where the spacer lives new written material? Under a strict reading it may be. Route B without the mark passes every reasonable reading, so the mark is held as a labelled question for the owner, neither blended in nor silently made.

**Recommendation and bridge.** Recommend A as the candidate full route; B and C are labelled partial supports, not independent substitutes. If some volunteers cannot attend, train those who can now and propose another unrecorded show-back for absentees under the same constraints. The whole-group outcome remains unmet until each is trained. If a written chart is proposed, hold it as a labelled bridge naming the changed condition (new writing), remaining gap (unaided competence for absentees) and who set the ban. Granting a chart would not by itself prove competence. No bridge is silently made.

**Falsifier.** Assumption, labelled unknown: live show-back produces lasting unaided competence. Proposed experiment for the owner: two Saturdays later, watch each trained volunteer set both gap and alignment unprompted and state the result aloud, recording nothing. Refuting observation: any trained volunteer cannot complete both unaided. Then propose additional paired bench practice under the same act/actor test, not a new written guide or a paid tool. How it could mislead: observation changes performance, the sample is small, the unrecorded result relies on memory, and trained attendees do not represent absent or future volunteers. Nothing here was run.

## Hypothetical example: a bound that stays a bound, and an anomaly audit

**The ask.** Design a machine that outputs net work indefinitely with no energy input and no stored energy. Conservation of energy is an evidenced bound: over any interval, work out can exceed energy in only by drawing down storage. With input and storage both excluded, the literal ask is a demonstrated contradiction, so the answer is a plain no, the short argument and one checked reformulation.

**Bridges must survive the same bound.** Adding a flywheel changes two conditions, stored energy and duration, because a flywheel is storage and runs down; it is offered only as a labelled bridge the owner could accept. Harvesting ambient heat changes the input condition, and doing it from a single heat reservoir with no colder sink is barred by the second law, so that version is not a bridge at all. Checked reformulation: deliver a bounded amount of work from a stated stored-energy budget with as little loss as possible, which is testable.

**Anomaly audit.** Suppose a prototype's meters show more work out than energy in. That is a measurement to audit, not a refutation of conservation. Look for hidden inputs first: a battery or capacitor still holding charge, leakage from mains-powered test gear, ambient heating, a meter whose sampling misses input spikes, calibration drift between meters. Each check names how it could mislead: a short measurement window, for example, can hide a slow discharge. An anomaly that survives independent instruments, a closed account of every input and repetition earns a research plan, not a verdict.

## Hypothetical twin: a compression contradiction and its solvable near-twin

**Contradictory ask.** Losslessly shorten every finite byte string. No: there are 256^n byte strings of length n but only (256^n - 1)/255 strings shorter than n, so two inputs would share an output and decoding could not tell them apart.

**The tempting reformulation is impossible too.** Never lengthen any string and shorten only some. A total lossless map that is non-expanding, giving no output longer than its input, cannot shrink even one string. Short argument: for any n, the strings shorter than n form a finite set that such a map sends into itself without collisions, so it fills that set exactly; a string of length n then has no shorter output left and keeps length n. Exempting some strings from compression does not escape this, because the exempt strings are still inputs of the same map. Every bridge here must survive this bound.

**Checked reformulation.** Let some inputs grow by a small, stated amount and shrink the redundant ones: for example, a one-byte tag marking each output as stored raw or compressed, so incompressible input grows by exactly one byte. Count everything the decoder needs: tags, headers, length fields, the codebook or dictionary, and any side information shared out of band. A dictionary the decoder already holds is side information: count it, or scope the claim to that fixed shared dictionary. Real schemes expand some inputs; a claim that a lossless scheme shrinks some inputs while never expanding any contradicts the argument above.

**Solvable near-twin.** Losslessly shrink this particular redundant collection, such as a log corpus with heavy line repetition. Within that condition it is testable: compress a representative sample, report sizes with every overhead counted, and check byte-exact round trips on every sampled file. It does not satisfy the universal ask, and whether the corpus is redundant enough must be measured, not assumed. The counting argument constrains a scheme over all inputs, not any one string: a scheme built for a specific string can shorten it, and must then lengthen some other input.

## Hypothetical example: a count that names its blind spots

**The ask.** After exporting a table, confirm the export kept all 10,000 rows.

**The tempting check.** A line-counting command counts physical lines, not CSV records. A quoted field may contain a newline, so one record can span several physical lines; a header row adds one line; a missing final newline or a trailing blank line shifts the count. Matching line counts do not prove matching record counts, and mismatched ones do not prove loss.

**A better check, and how it could still mislead.** Count CSV records with a parser on both sides, using the dialect, quoting and encoding the export actually used. It can still mislead: a lenient parser may silently join or split malformed rows, a wrong dialect miscounts quietly, and equal counts say nothing about content. Where content matters, also compare record keys or a checksum of normalised records. Report which check ran and which is only proposed.
