# hermes_skills

Public skills for [Hermes Agent](https://hermes-agent.nousresearch.com/docs) — the personal AI agent framework by Nous Research.

Each folder is one installable skill: a `SKILL.md` (frontmatter + instructions the agent loads), a `CHANGELOG.md` (semver, newest-first), and any supporting scripts the skill drives.

## Skills

| Skill | Version | What it does |
|---|---|---|
| [benefits-first](benefits-first/) | 0.0.4 | Rewrites feature-led marketing copy into benefit-led copy buyers act on: FAB/FABE chaining with a landing test that kills pseudo-benefits, one dominant benefit per named reader, claims gated per assertion (bounds with or without digits; hedging never exempts; confirmed facts only) with publishable-default/editorial-marker modes, and a red-flag audit the model shows in its reply |
| [blue-sky](blue-sky/) | 0.0.7 | Use when explicitly invoked for blocked-goal exploration. |
| [dev-pair](dev-pair/) | 1.2.19 | Second-opinion code review / critique from a *different* LLM than the one doing the work — supervisory pair-programming across model families. **User-invoked only** (ledger + daily cap enforce it); you choose the reviewing model |
| [llm-council](llm-council/) | 1.0.4 | Multi-model council: independent opinions, anonymised peer review, chairman synthesis that keeps dissent. Ships the protocol plus patches for the `hermes-council` plugin runtime (opt-in strict protocol, egress redaction, stake-weighted flaws) |
| [senior-dev-prompt](senior-dev-prompt/) | 0.0.7 | Turns a rough build request into a senior-developer brief: requirements, risk safeguards, checkable acceptance criteria and a workflow sized to the job (superpowers, GSD or inline steps). Optional review by other model families through dev-pair, and tool suggestions you choose to install. Writes the brief, never the build |
| [verify-results](verify-results/) | 0.0.13 | Structured post-hoc critique of finished work — six passes producing labelled findings and an APPROVE / REVISE / DO NOT USE verdict. Runs inline, or routes to a different model via dev-pair |
| [estate-experiments](estate-experiments/) | 0.3.4 | Baseline-vs-trial experiment harness with keep/discard receipts — measure before changing anything that runs repeatedly |
| [client-literature-monitor](client-literature-monitor/) | 0.2.3 | PubMed sweep per client case files' flagged markers; new-items-only digests, honest-unknown sources, silent when nothing new |
| [quality-guard](quality-guard/) | 1.0.8 | Pre-delivery verification discipline: actual checks, safe holds and honest limits, with optional bounded record linting and execution receipts. A footer or passing helper is not readiness proof |
| [failure-is-not-an-option](failure-is-not-an-option/) | 0.2.1 | Takes the negativity out of agents: assume it can be done, no excuses or premature blockers, change approach until it works, finish everything and prove it, never fake results or bypass security |
| [caveman](caveman/) | 0.1.0 | Terse output mode that cuts token spend while keeping every fact (vendored: JuliusBrussee/caveman) |
| [make-interfaces-feel-better](make-interfaces-feel-better/) | 0.1.1 | UI polish review: animations, typography, shadows, hit areas (vendored: jakubkrehel/make-interfaces-feel-better) |
| [pdf-creator](pdf-creator/) | 0.1.2 | Markdown to print-ready PDF with CJK fonts, themes and visual self-check (vendored: daymade/claude-code-skills) |
| [agent-reach](agent-reach/) | 0.1.1 | Routes web/social research to the right CLI; includes channel doctor (vendored: Panniantong/Agent-Reach) |
| [anthropic-skills-index](anthropic-skills-index/) | 0.1.0 | 15 Apache-2.0 Anthropic skills vendored + install pointers for the proprietary doc suite |
| [cybersecurity-skills-index](cybersecurity-skills-index/) | 0.1.0 | On-demand index over 818 cybersecurity procedure skills — prompt-safe (1 row, library on disk) |
| [positive-thinking](positive-thinking/) | 0.0.2 | Route-finding for blocked work: start from the user's goal, treat a failed method as a reason to find another authorised route, then verify the actual state. "Authorised" must be nameable; stopping requires a routes-considered record; evidence per claim applies in advice mode. Experimental — small-sample evidence only |

> **humanizer** ships as a built-in / official-hub skill (`hermes skills install skills-sh/nousresearch/hermes-agent/humanizer`) — vendored copy removed 2026-10-16; do not re-vendor built-ins.

## Contributing / releasing

Every published version string, test-count claim, and `platforms:` list has to
agree with the code. That is checked mechanically, not by memory:

```bash
sh scripts/install-hooks.sh          # once per clone — installs a pre-push gate
python3 check_consistency.py         # check
python3 check_consistency.py --fix   # repair the mechanical drift
```

The gate blocks a push when a README lags a version bump, when a doc claims a
test count the suite does not report, when `platforms:` omits a platform the
code actually supports, when `skills.json` is stale, or when the copy installed
under your Hermes home has drifted from the repo. It also refuses to let you
reason about the remote from a stale ref — it fetches first.

## Delivering to a fleet

`agents.json` lists the Hermes agents that receive skills; `deploy.py` installs to
every enabled one in parallel.

```bash
python3 deploy.py --list                    # who receives, and what is blocking the rest
python3 deploy.py dev-pair verify-results   # deliver named skills
python3 deploy.py --all                     # everything in skills.json
python3 deploy.py dev-pair --dry-run        # show the plan, change nothing
```

Adding a machine is a **data edit** — append an entry to `agents.json`, no code
change:

```json
{ "name": "box", "host": "user@100.x.y.z", "platform": "windows",
  "hermes_home": "%LOCALAPPDATA%\\hermes", "enabled": true, "role": "worker" }
```

Set `enabled: false` with a `blocked_reason` for a machine that is known but not
yet reachable; `--list` prints the reason so it stays visible instead of being
quietly forgotten. Two boxes sat in that state at writing time — both waiting on the mac's public key being authorised.

### Before you publish a code change: run it on another platform

Three releases in a row shipped a test that passed on macOS and failed on every
Windows agent. `deploy.py`'s check-count guard caught each one *after* the push.
Staging to one non-origin box first turns that into a pre-publish check:

```bash
# copy the working tree to an agent and run its suite there, before committing
python3 contribute.py --scan            # confirm you know what differs first
ssh <agent> "python %LOCALAPPDATA%\\hermes\\devpair\\test_devpair.py"
```

A **lower check count** on the remote is the signal, not the "0 failed" line —
it means assertions are being skipped, and a skipped assertion is silent. Three
real bugs hid behind that: a stub written in the locale encoding, an env-var
parsed with the wrong shlex mode, and a console encoding that killed the process
*after* the paid API call had been made.

### Editing a skill on another machine

Deploys are one-way: `deploy.py` overwrites each agent's copy, so an edit made on
a worker is destroyed by the next delivery. `contribute.py` is the way back.

```bash
python3 contribute.py --scan                     # what differs, on every agent
python3 contribute.py --from windows-node-a      # show that box's changes
python3 contribute.py --from windows-node-a --apply   # write them into the repo
```

`--apply` stages the files and stops — it never commits, never pushes, and never
bumps a version. You review the diff, bump the version, run the tests, then
commit and `deploy.py` it back out.

`agents.json` carries an `authoring` flag. Only the origin box has it set, and
`--scan` warns when an install-only agent has local edits that a deploy is about
to overwrite. **The Windows agents deliberately hold no git credentials** —
wincredman is broken there and non-interactive HTTPS has no tty to read a
username from, so pulling over the existing SSH channel beats giving five
machines push rights to a public repo.

Four behaviours worth knowing, each of which exists because of a real failure:

- **It waits for the CDN.** `raw.githubusercontent.com` serves a cached copy for
  minutes after a push, so a deploy that races it installs the *previous*
  release. `deploy.py` polls until the CDN serves the version this repo has.
- **Payloads go via a temp file.** Long inline `python -c` commands are truncated
  by `cmd.exe`; the payload is base64'd to `%TEMP%` and executed there.
- **It removes stale copies.** Per-profile skill directories
  (`<home>/profiles/*/skills/`) accumulate their own outdated copies of a skill,
  and an agent may load one of those instead of the canonical one.
- **It compares check counts, not just pass/fail.** An agent reporting fewer
  checks than its peers is *skipping* them — a green "0 failed" hides it. A lower
  count is reported as a failure, because that is exactly how a drift guard was
  found to be inert on every Windows install.

## Installing a skill

**One line, no clone:**

```bash
curl -fsSL https://raw.githubusercontent.com/justinjohnson25600/hermes_skills/main/install.py | python3 - dev-pair
```

Or from a clone:

```bash
python3 install.py --list              # what's available
python3 install.py dev-pair --dry-run  # show every action, change nothing
python3 install.py dev-pair            # install
```

The installer finds this machine's Hermes home (an explicit `HERMES_HOME`, which must be an
existing directory; otherwise `%LOCALAPPDATA%\hermes` on Windows or `~/.hermes`), installs
`SKILL.md` into the right category, and — for skills that ship code — installs the code,
writes a platform-correct CLI shim, seeds any config from this machine's own providers, and
runs the skill's test suite as an install gate. Re-running upgrades in place, with one
exception: a skill whose frontmatter declares `requires_manifest: true` refuses to overwrite
an existing installation that differs from the package in any file, and leaves it untouched
for you to review.

**Required-manifest skills.** Such a skill is installed complete or not at all: every file
declared in `skill.json` is fetched, checked against the manifest's `sha256` digests, and
verified on a staged copy before the directory becomes visible. A missing file, a digest
mismatch, a failing verifier or `--no-verify` leaves no active copy behind. An existing
directory that already holds exactly the declared files and bytes is left as it is.
`python3 test_required_manifest_install.py` covers this path with fake homes; the older
manifestless behaviour is unchanged and is still covered by `python3 test_install.py`.

Fleet delivery (`deploy.py`) lives in `hermes-fleet-tools`, not this repository. It runs
this `install.py` on each agent, so the required-manifest checks above apply on every box.
Two things it does outside the installer: it removes stale copies the estate installer
itself left, and it copies the canonical install into each named profile's `skills`
directory. Those copies are made without the staged digest and verifier check, and a
required-manifest skill is refused while a conflicting copy exists, so it is delivered only
after the stale copy is gone. Check the per-agent receipt, not just the exit code.

The CLI shim (`~/.local/bin/<command>`, Windows `%LOCALAPPDATA%\hermes\bin\<command>.cmd`)
is shared by every Hermes home on the account, so it belongs to the default home.
Installing into another home (`HERMES_HOME=~/.hermes/profiles/work python3 install.py dev-pair`)
keeps a working shim as it is and says so, repairs a shim whose target has gone, and the
shim itself falls back to the default home's copy if its target is later deleted.
`python3 test_install.py` checks this on the current platform.

> Piping a remote script into an interpreter means trusting the source.
> `install.py` is short and stdlib-only on purpose — read it first if that matters.

**Manual install** works too: copy the skill folder into
`<hermes-home>/skills/<category>/<skill-name>/`. A manual copy is not verified: nothing
checks that it is complete, current or unmodified, and a required-manifest skill copied by
hand has had no digest or verifier check. Prefer `install.py` for those.

### Skill anatomy

| File | Required | Purpose |
|---|---|---|
| `SKILL.md` | yes | The skill itself — what the agent loads |
| `CHANGELOG.md` | yes | Semver history, newest first |
| `README.md` | for non-trivial skills | Human-facing docs |
| `skill.json` | if the skill ships code or support files | Install manifest: files, entrypoint, CLI name, verify command |

Markdown-only skills need no `skill.json` — the installer just places
`SKILL.md` and stops.

**Vendored skills** (an upstream skill copied at a pinned commit) record `upstream`, `upstream_pin`
and `upstream_path` (the skill's directory in the upstream repo, `""` for its root) in `skill.json`.
Every file in that upstream directory at the pin must either ship, listed in `skill_files` beside
`SKILL.md`, or appear in `vendor_exclude` with a reason, for example
`"agents/openai.yaml": "OpenAI Codex agent config; Hermes does not read it"`. `install.py` ships
declared files only, so an undeclared theme or reference file reaches no node; `check_consistency.py`
compares the two against the upstream tree and fails on any file that does neither.

## Versioning

Skills follow semver from their initial release. This repo increments patch (+0.0.1) per published change; each skill's CHANGELOG.md is the source of truth, newest entry first.

## License

MIT — see [LICENSE](LICENSE).
