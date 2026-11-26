# Running and auditing the hermes-council runtime

These steps describe the plugin as field copies used it. The task names (`council_member`, `council_review`, `council_chairman`) appear in this folder's plugin patches; the CLI subcommands below are field-observed and not in the patches, so confirm them with the installed plugin's help before relying on them.

## Check it is live

- `hermes plugins list` should show `hermes-council` enabled.
- `hermes council list` shows the seats and their models. Unset seats are skipped, so check the roster before each run.

## Run it

- `/council <question>` in chat, or the `council_deliberate` tool (toolset `council`). The tool returns the chairman's synthesis and a run id. The tool path is the one field use confirmed end to end.

## Cost

- Compact (default) with N seats and peer review: 2N+1 billed calls, nine for four seats. Strict: up to 3N+1. The call table is in README.md.
- Strict is self-excluded peer review, not fresh reviewers. Confirm the call count with the user before a run on a paid plan, and state it.

## Verify it ran

- Note the line count of `logs/agent.log` before the run, then count the lines naming the `council_member`, `council_review` and `council_chairman` tasks that appear after it. No such lines means a single model call, not a council.

## Audit limits

- The archive at `$HERMES_HOME/council/runs/<run id>.json` holds the query and the chairman's synthesis only. Seat answers, rankings and dissent are not in it. Report the result as the chairman's synthesis and do not attribute positions to individual seats.

## Roster check

- Before calling a panel independent, check the roster's models against the log. Seats that differ only by version within one family, on one provider, are a second pass with shared blind spots.

## Treat the output as a draft

- The synthesis was produced without tools. Open the source behind every figure, cost and legal or policy duty before you deliver it, and leave out anything you cannot confirm.
