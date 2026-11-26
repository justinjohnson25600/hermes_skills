# Packet discipline for council reviews

The packet is the one evidence set every reviewer sees. Keep it stable once dispatched.

## Artefact in every prompt

- For a document, code change or other artefact, include the artefact itself, or its exact path and hash, in every member's prompt. A completed call that lacks the artefact is not a completed review.

## Facts file

- Claims that Stage 1 could not see, but that you verified afterwards (a code path, a live data shape, a status vocabulary, a caller that catches an exception), go into a neutral facts file beside the packet.
- State facts only. Never say which answer a fact supports: reviewers then refute wrong claims instead of ranking rhetoric.
- Dry-run the packet (evidence, facts and answers) to confirm it fits without truncation.

## Size

- Print each packet's character count before dispatch.
- If it exceeds the transport cap, split it into subset packets. Each subset states what the others established. Merge the rankings and disclose the split in the synthesis.
- Drop a file only when splitting is impossible, and say so in the ask. Never send a silently truncated packet: a reviewer that sees only the visible part ranks it confidently and may not flag the gap. Checking coverage on each returned review catches truncation even when the size check was skipped.

## Seal

- Save the file hashes at dispatch.
- Keep later chairman probes, draft rulings and generated outputs outside the packet.
- If a later observation changes the decision, record it as evidence gathered after dispatch. Do not rewrite the shared packet, and do not imply the reviewers considered it.

## Chairman's list

- Before dispatch, the chairman writes its own answers to the open questions in a file beside the packet. The synthesis says it predated the seats. Seats that contradict it are triaged point by point; disagreement is never averaged away.

## The user's preferred answer

- Keep only the positions, controls and trade-offs the user actually stated.
- Do not add confidence levels, flip conditions, ENDORSE lines or stronger risk claims the user did not make. The member standing orders do not apply retroactively to the user's words.
- The chairman checks the paraphrase before any review call. If it misrepresents the user, correct the packet and re-run the reviews; do not attribute the resulting criticism or rank to the user.
