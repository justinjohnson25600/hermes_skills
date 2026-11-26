# Running seats without the plugin

Use this when the hermes-council plugin is unavailable, or when the user wants each seat on a named provider route. It is the same protocol as SKILL.md, with the seats driven directly.

## Runner shape

- All Stage 1 seats start in parallel, each on its own (provider, model) route and its own session.
- Stage 2 reviewers are fresh calls. Each reviewer's packet excludes that reviewer's own Stage 1 answer.
- Seed the label shuffle so the packet can be rebuilt from the banked transcript, and keep the seat-to-label map in the transcript.
- Sanitize responses by deleting self-identifying sentences. Do not substitute tokens across the text: a find-and-replace on persona words corrupts ordinary prose.
- Ask reviewers for strict JSON: ranking, flaws per response, decision-changing flaws, disagreements, confidence mismatches. Parse with a tolerant fallback, so a fenced or prose reply cannot crash the stage.
- Bank the full transcript before synthesizing: question, fact pack, seats, raw Stage 1, raw reviews, label map and each seat's reported route. The synthesis cites that file.

## Route checks

- Resolve each spoken model name against the provider's model catalog before launch. Keep provider and model as separate arguments.
- Probe each route once with a one-line prompt in the foreground. A seat that dies after ten minutes on a wrong route wastes the panel.
- Count only answers whose reported model matches the requested seat. Record a failed route as empty with its exact failure. Never substitute another model, and never rank an empty answer.

## Process handling

- Write the question to a file, and send each seat's output to a file, run in the background. Piped stdout can return empty while the answer is still being generated, and a file survives a shell timeout.
- On Windows, do not pass a multi-line prompt through a shell string. The shell can cut it at the first newline, and every seat then answers as if no question was asked, while its route looks healthy. Pass the full prompt as one argument to the resolved executable, or read it from a file.
- Read each seat's model from its per-call usage receipt, not from its answer.

## Quorum

- Three or more verified seats: run blind cross-review of the answered responses, and lower confidence for the missing seats.
- Fewer than three: stop before Stage 2 and the tally. Report a partial advisory, bank the packet, and resume the missing routes when they recover.
- Two seats, only when the user commissions a two-seat cross-review: each fresh reviewer checks the other seat's answer. Say that with n = 2 the tally carries no signal, since each reviewer tends to rank its own answer first. Use flaws, disagreements and a falsifier as the headings; there is no Verdict or Consensus.
