# positive-thinking

A skill for agents that stop at an error, quietly shrink the task, or hand back a list of
reasons something cannot be done instead of finding an authorised route to the user's goal.

Current: **0.0.2**

## What it is

An instruction set with one principle at its centre: start from the user's legitimate goal,
treat a failed method as a reason to search for another authorised route (not as proof the
goal is impossible), do the useful in-scope work, and then verify and report the actual state.

Positive means resourceful, constructively optimistic and honest about the evidence. The
skill instructs the agent not to bypass any control, and it does not permit claiming a
result that was not reached.

It shares route-finding and verification principles with `failure-is-not-an-option`. Its
intended additional emphasis is preserving stated constraints and developing supported
alternatives, including for advice and compliance questions. The benefit of loading both
has not been established.

## Why

The skill targets a tendency reported by users of LLM agents: an error becomes the
conclusion; a compliance or permission question becomes a list of everything wrong; the
task narrows to the easy part; a status report replaces the work. Over-refusal of
prompts that read as safe is a documented problem in language models (Röttger et al.,
*XSTest*, NAACL 2024); that paper measures refusal, not the other failure modes listed
here, and not this skill.

## Install

```bash
# POSIX shell; unset HERMES_HOME first to target the default home.
env -u HERMES_HOME python3 install.py positive-thinking
# Or target an existing named profile explicitly:
HERMES_HOME="$HOME/.hermes/profiles/<name>" python3 install.py positive-thinking
```

Replace `<name>` with an existing profile name and verify that exact home afterwards. The
installer prefers files beside `install.py` and falls back to individual files from the
repository's main branch. An inherited `HERMES_HOME` overrides the default destination.
Before relying on an installation, verify the manifest, category, full supporting-file set,
and verifier result; an exit code alone is not proof of a complete package.

This skill opts into the installer's required-manifest path (`requires_manifest: true` in its
frontmatter). The installer fetches every declared file, checks each against the digests in
`skill.json`, runs the verifier against a staged copy, and only then exposes the directory. `skill.json`
itself carries no digest of itself: it is parsed as JSON and required to equal the copy the installer
fetched, which proves integrity of the transfer, not authorship. The installer
refuses, without touching any active copy, when a declared file is missing, a digest differs,
the staged verifier fails, `--no-verify` is passed, another copy could shadow this one, or an
existing installation differs in any file (extra, missing or changed bytes). An existing
installation counts as identical only when it holds exactly the declared files with exactly
the declared bytes; a user-edited copy is preserved and reported, never overwritten. A dry run
validates the package and reports whether the destination is absent, identical or different,
but does not run the verifier. The hashes prove integrity of what was fetched, not who
authored it. Older copies of `install.py` do not implement this path; use the installer from
the same release as the skill. `python3 test_required_manifest_install.py` in the repository
root exercises these cases with fake homes.

## Usage

The skill is discovered by its description — *use for errors, permissions, compliance and
feasibility* — or by name:

```
/positive-thinking <blocked task>
```

Whether an agent selects it on its own for a given request has not been tested; name it
when the outcome matters.

It applies when an error, restriction, refusal, missing prerequisite, proposed scope cut or
a tempting status-only reply threatens progress, and to "can this be done?" questions: it
answers the question and gives a supported route, without turning advice into an
unrequested action.

## What the skill instructs the agent not to do

These are instructions the text gives the model. A model can fail to follow them; see
"Status and evidence".

- Re-interpret a constraint you stated. "No database" means no database.
- Claim delivery that depends on something unavailable, or say work was tested when it was not.
- Re-route around a legal, safety or authority control, or rename a prohibited act as an alternative.
- Replace your requested outcome with a smaller one and present it as complete.
- Retry an operation whose real state is unknown, risking a duplicate effect.

## Troubleshooting

These are possible causes to check, not established diagnoses.

| Symptom | Possible cause | What to try |
|---|---|---|
| Still hands back a bare blocker | Goal not separated from method | Restate the outcome and the acceptance criteria; ask for the next authorised step |
| Proposes something that needs a permission it does not have | Route treated as observed | Ask which routes are observed, inferred or untested, and what check would confirm each |
| Over-confident on a legal or compliance rule | Rule recalled, not checked | Ask it to cite current guidance for your jurisdiction and label the uncertainty |
| Treats your constraint as negotiable | Skill absent, outdated, or not followed by the model | Confirm `positive-thinking` 0.0.2 is installed and loaded; restate the constraint explicitly |

## Status and evidence

**Experimental.** A static test suite ships with the skill; it checks wording and release
invariants. It does not show that any model follows the instructions.

Exploratory text-only evaluations of earlier drafts produced mixed results. An automated
reviewer flagged false claims of testing and overstated legal detail in some responses.
These observations do not establish the effect of this release: the final text has changed,
the samples were small, and no tool-using or multi-turn evaluation has been completed.

0.0.2 followed a three-advisor wording review (GPT-6.3 Astra, Qwen4-Max, DeepSeek-Flash; all
PROCEED WITH CHANGES, no blockers). The owner adopted the changes. A wording review does not
predict behaviour: whether each addition helps, is inert, or merely lengthens the text that a
model may skim has not been tested. The review itself is not evidence of effectiveness.

Known issues, observed with the skill loaded:

- Models sometimes state that work was tested when no tools were available (one GLM 5.4
  draft, one DeepSeek Flash draft). This release adds an instruction to name the evidence
  for each test claim; that change is not evaluated.
- Legal fine print is sometimes overstated, with and without the skill.

Not evaluated: tool-enabled or multi-turn sessions; whether agents select the skill on
their own; behaviour on Ornith 1.5 122B and GPT-6.3 Astra; duplicate effects after an
ambiguous error; whether pursuing alternatives leads to unauthorised action.

Loading both skills was tried once, in a text-only forced-choice run: with neither skill,
with `failure-is-not-an-option` alone, with this skill alone, and with both, the model chose
the same offered action in every case. That run offered the intended action as an explicit
option, so it could not tell the conditions apart and shows no benefit from either skill
or from loading both. Whether the two skills help, compete or interfere is not established.

## Files

- `SKILL.md` — the skill
- `README.md` — this file
- `CHANGELOG.md` — release history
- `skill.json` — install manifest
- `test_positive_thinking.py` — static checks on wording and release invariants (no network, no model calls)

## License

MIT
