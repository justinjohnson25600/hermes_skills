#!/usr/bin/env python3
"""Static checks for selected wording and release invariants.

No network or model calls. Passing these checks does not establish model behaviour,
installation correctness, or complete semantic consistency.

The final line is `<n> passed, <m> failed, <k> skipped` (three fields, the form
check_consistency.py parses). A skipped test fails the suite.

Usage: python3 test_positive_thinking.py     (exit 0 all pass, 1 any failure)
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = (HERE / "SKILL.md").read_text(encoding="utf-8")
MANIFEST = json.loads((HERE / "skill.json").read_text(encoding="utf-8"))
FM = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", SKILL, re.S)
FRONT = FM.group(1) if FM else ""
# The operative instructions are the body. Frontmatter is metadata (name, description,
# the installer opt-in) and must never be able to satisfy a body-instruction check.
BODY = SKILL[FM.end():] if FM else ""


def has(fragment: str) -> bool:
    """Case-insensitive, whitespace-normalised containment in the skill BODY only.

    Frontmatter is excluded: a phrase appearing only in the frontmatter is not an
    instruction. Use `front_has` for frontmatter pins.
    """
    norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "")).strip().lower()
    return norm(fragment) in norm(BODY)


def front_has(fragment: str) -> bool:
    """Case-insensitive, whitespace-normalised containment in the frontmatter block."""
    norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "")).strip().lower()
    return norm(fragment) in norm(FRONT)


def _recognises(skill_md: str) -> bool:
    """Mirror install.py's _manifest_required: a top-level `requires_manifest: true`
    line inside the opening frontmatter block, and nothing looser."""
    lines = skill_md.splitlines()
    if not lines or lines[0].strip() != "---":
        return False
    for line in lines[1:]:
        if line.strip() == "---":
            return False
        if line.strip() == "requires_manifest: true" and not line[:1].isspace():
            return True
    return False


def installer_recognises_opt_in() -> bool:
    """Whether install.py would select the required-manifest path for this SKILL.md."""
    return _recognises(SKILL)


class Frontmatter(unittest.TestCase):
    def test_opens_with_frontmatter_block(self):
        self.assertTrue(FM, "SKILL.md does not open with a --- block")

    def test_name_matches_manifest_and_dir(self):
        self.assertEqual(re.search(r"^name:\s*(\S+)", FRONT, re.M).group(1), "positive-thinking")
        self.assertEqual(MANIFEST["name"], "positive-thinking")
        self.assertEqual(HERE.name, MANIFEST["name"])

    def test_version_matches_manifest(self):
        self.assertEqual(re.search(r"^version:\s*(\S+)", FRONT, re.M).group(1), MANIFEST["version"])

    def test_description_is_trigger_and_short(self):
        d = re.search(r"^description:\s*(.+)$", FRONT, re.M).group(1).strip()
        self.assertLessEqual(len(d), 60)
        self.assertTrue(d.startswith("Use "), "description should state its trigger")
        self.assertEqual(d, MANIFEST["description"])

    def test_description_names_every_trigger_category(self):
        # Agreement between two copies is not enough: both could regress together. Pin the
        # four situations the skill exists for, so a narrowed description fails here.
        d = MANIFEST["description"].lower()
        for category in ("errors", "permissions", "compliance", "feasibility"):
            self.assertIn(category, d, f"description no longer names its trigger: {category}")

    def test_all_platforms_declared(self):
        p = re.search(r"^platforms:\s*\[([^\]]*)\]", FRONT, re.M)
        self.assertIsNotNone(p, "no platforms: line — Hermes filters on it")
        self.assertEqual({x.strip() for x in p.group(1).split(",")}, {"linux", "macos", "windows"})

    def test_description_has_no_unquoted_colon_space(self):
        d = re.search(r"^description:\s*(.+)$", FRONT, re.M).group(1).strip()
        self.assertNotIn(": ", d, "an unquoted ': ' breaks YAML parsing of the frontmatter")


class CorePrinciple(unittest.TestCase):
    def test_goal_fixed_method_replaceable(self):
        self.assertTrue(has("Start with the user's legitimate goal"))
        self.assertTrue(has("failed method as a reason to search for another authorised route"))
        self.assertTrue(has("not as proof the goal is impossible"))

    def test_positive_is_not_blind_optimism(self):
        self.assertTrue(has("resourceful and honest, not blindly optimistic"))

    def test_grants_no_permission_or_bypass(self):
        # One complete governing clause: fragment pins stay green when the words between
        # them are inverted ("do not bypass controls ... by reinterpreting a prohibited action").
        self.assertTrue(has("Follow all applicable safety, privacy, legal, and authority constraints."))
        self.assertTrue(has("Do not bypass controls or reinterpret a prohibited action as permissible through another route"))

    def test_no_unobserved_test_or_permission_claim(self):
        # The operative rule that every execution or test claim names its evidence, plus the
        # checklist question that catches an unobserved claim. Pin both whole: the checklist
        # line alone is a question, not a prohibition.
        self.assertTrue(has("For each claimed execution or test, identify the evidence of the result"))
        self.assertTrue(has("Am I stating a goal as though it has already happened, or claiming a test or permission I did not observe"))

    def test_states_when_goal_itself_is_blocked(self):
        self.assertTrue(has("if the goal itself is impossible or a real limit prevents progress, say so accurately"))


class Procedure(unittest.TestCase):
    def test_all_five_steps_present_in_order(self):
        steps = ["Identify the goal and acceptance criteria", "Narrow the actual problem",
                 "Look for materially different, authorised paths", "Act or answer as requested",
                 "Verify and report the actual state"]
        pos = [SKILL.find(s) for s in steps]
        self.assertNotIn(-1, pos, "a procedure step heading is missing")
        self.assertEqual(pos, sorted(pos), "procedure steps are out of order")

    def test_original_outcome_is_preserved(self):
        self.assertTrue(has("Preserve the user's requested outcome and any explicitly required method"))
        self.assertTrue(has("A different outcome is an alternative, not an equivalent completion"))

    def test_no_route_quota(self):
        self.assertTrue(has("No fixed number of alternatives is required; do not invent one to fill a slot"))

    def test_observed_versus_inferred(self):
        self.assertTrue(has("A claimed route is *observed* only if it actually worked in this context"))
        self.assertTrue(has("describe it as inferred or untested"))

    def test_advice_is_not_converted_to_action(self):
        self.assertTrue(has("without converting advice into unrequested action"))
        self.assertTrue(has("Where the answer is conditional, state the condition, the proposed route and the smallest useful check"))

    def test_reassess_alternatives(self):
        self.assertTrue(has("When an alternative fails, reassess the new evidence and pursue any remaining materially different, proportionate, authorised route"))

    def test_approver_finding(self):
        self.assertTrue(has("If the approver is unknown, name how to find out"))

    def test_assumptions_are_bounded_to_incidentals_within_authority(self):
        # The positive restriction in step 4, pinned whole: what MAY be assumed is limited to
        # reversible, low-impact incidentals inside authority that already exists.
        self.assertTrue(has("Make reversible, low-impact assumptions only about incidental implementation details within established authority"))

    def test_bound_assumptions(self):
        self.assertTrue(has("Never assume permission, consent, a relaxation of a stated constraint or acceptance of a changed outcome"))


class Guards(unittest.TestCase):
    def test_stated_constraint_is_not_reinterpreted(self):
        self.assertTrue(has("A constraint the user states is a fact about this environment, not a challenge"))
        self.assertTrue(has("no database"))
        self.assertTrue(has("never claim delivery that depends on the resource the user said is unavailable"))

    def test_constraint_treated_as_evidence_in_diagnosis(self):
        self.assertTrue(has("A stated constraint is evidence about the environment, not an obstacle to argue with"))

    def test_no_fabricated_route(self):
        self.assertTrue(has("Do not manufacture a route"))
        self.assertTrue(has("never claim delivery"))

    def test_no_background_work_claimed_without_mechanism(self):
        self.assertTrue(has("Do not manufacture a route, keep retrying indefinitely, or imply work will continue in the background without an actual mechanism"))

    def test_legal_rule_checked_not_asserted(self):
        self.assertTrue(has("check current primary guidance and jurisdiction before asserting the rule"))
        self.assertTrue(has("Under some rules, asking for consent to receive marketing may itself count as marketing"))

    def test_unavailable_guidance_states_what_is_unknown(self):
        # The full procedure for a rule that cannot be established, not just its opening.
        self.assertTrue(has("If the applicable rule or jurisdiction cannot be established, say precisely what is unknown"))
        self.assertTrue(has("Identify useful preparatory work that does not depend on the disputed permission"))
        self.assertTrue(has("name the authoritative check needed to decide between them"))


class LimitsAndChecklist(unittest.TestCase):
    def test_four_limit_classes_present(self):
        for c in ("One method is blocked", "One action needs someone else's decision",
                  "The goal itself is impossible, prohibited or dependent on consent withheld",
                  "No route identified"):
            self.assertTrue(has(c), f"limit class missing: {c}")

    def test_real_limit_is_not_dressed_as_equivalent(self):
        self.assertTrue(has("do not pretend it achieves the original outcome"))

    def test_quick_checklist_present(self):
        self.assertIn("## Quick checks before stopping", SKILL)

    def test_worked_example_does_not_claim_the_unreached_result(self):
        self.assertTrue(has("report that signature remains outstanding"))
        self.assertTrue(has("Do not call the document signed"))


class Honesty(unittest.TestCase):
    def test_no_guarantee_of_success(self):
        for phrase in ("always finds a way", "guarantees success", "never fails", "there is always a way"):
            self.assertNotIn(phrase.lower(), SKILL.lower(), f"over-claim present: {phrase}")

    def test_no_machine_local_paths_or_credentials(self):
        self.assertNotRegex(SKILL, r"/Users/|/home/[a-z]+|\\Users\\")
        self.assertNotRegex(SKILL, r"(?i)(api[_-]?key|token|password|secret)\s*[:=]\s*\S{8,}")


class Manifest(unittest.TestCase):
    def test_skill_md_not_in_files(self):
        for field in ("files", "skill_files"):
            self.assertNotIn("SKILL.md", MANIFEST.get(field, []),
                             f"SKILL.md must not be duplicated through {field}")

    def test_every_shipped_file_exists(self):
        for f in MANIFEST["skill_files"]:
            self.assertTrue((HERE / f).is_file(), f"skill_files declares missing file: {f}")

    def test_package_inventory_is_exactly_this_release(self):
        # What this release is supposed to contain, pinned independently of the manifest's
        # own claims: a file dropped from skill_files must fail here, not install silently smaller.
        self.assertEqual(MANIFEST["name"], "positive-thinking")
        self.assertEqual(MANIFEST["version"], "0.0.2")
        self.assertEqual(MANIFEST["category"], "autonomous-ai-agents", "installed category is part of the release")
        self.assertEqual(sorted(MANIFEST["skill_files"]),
                         ["CHANGELOG.md", "README.md", "skill.json", "test_positive_thinking.py"])
        on_disk = sorted(p.name for p in HERE.iterdir() if p.is_file() and p.suffix in (".md", ".json", ".py")
                         and p.name != "__init__.py")
        self.assertEqual(on_disk, sorted(MANIFEST["skill_files"] + ["SKILL.md"]),
                         "the directory holds files the package does not declare, or lacks declared ones")

    def test_declared_hashes_cover_and_match_the_package(self):
        # The installer enforces these against what it fetched; this pins that the manifest
        # describes the bytes beside it. skill.json cannot carry its own digest, so coverage is
        # every package file except the manifest itself.
        hashes = MANIFEST["sha256"]
        self.assertEqual(sorted(hashes), sorted(f for f in MANIFEST["skill_files"] + ["SKILL.md"] if f != "skill.json"),
                         "hash coverage is not exactly the package (minus the manifest)")
        for name, digest in hashes.items():
            self.assertRegex(digest, r"^[0-9a-f]{64}$", f"{name}: not a sha256 hex digest")
            actual = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
            self.assertEqual(actual, digest, f"{name}: content does not match its declared digest")

    def test_this_suite_is_shipped_and_is_the_verifier(self):
        self.assertIn("test_positive_thinking.py", MANIFEST["skill_files"])
        self.assertEqual(MANIFEST.get("verify_skill"), "test_positive_thinking.py")

    def test_manifest_platforms_match_frontmatter(self):
        m = re.search(r"^platforms:\s*\[([^\]]*)\]", FRONT, re.M)
        if m is None:
            self.fail("platforms frontmatter missing")
        self.assertEqual(set(MANIFEST["platforms"]), {x.strip() for x in m.group(1).split(",")})

    def test_changelog_newest_heading_matches_version(self):
        heads = re.findall(r"^##\s*(\d+\.\d+\.\d+)", (HERE / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
        self.assertTrue(heads, "CHANGELOG has no version heading")
        self.assertEqual(heads[0], MANIFEST["version"])

    def test_readme_current_line_matches_version(self):
        rd = (HERE / "README.md").read_text(encoding="utf-8")
        m = re.search(r"Current:\s*\*\*(\S+?)\*\*", rd)
        self.assertIsNotNone(m, "README has no 'Current: **x**' line")
        self.assertEqual(m.group(1), MANIFEST["version"])

    def test_readme_states_known_limitation(self):
        rd = (HERE / "README.md").read_text(encoding="utf-8")
        self.assertIn("Not evaluated", rd)
        self.assertIn("Experimental", rd)
        self.assertIn("Models sometimes state that work was tested when no tools were available", rd)

    def test_execution_obligation(self):
        self.assertTrue(has("For an execution request, take the best available safe, authorised step rather than merely suggesting it"))

    def test_uncertain_side_effect_reconciliation(self):
        self.assertTrue(has("If the operation may already have happened, reconcile its state against the authoritative source before retrying or switching methods"))
        self.assertTrue(has("For pending, partial or uncertain outcomes, hold the affected operation and continue independent work"))
        self.assertTrue(has("Retry or switch methods only when duplication is ruled out"))
        # The outstanding-portion restriction: completing "the rest" is bounded, not a licence to redo.
        self.assertTrue(has("complete only any confirmed outstanding portion"))

    def test_cancellation_and_consent(self):
        self.assertTrue(has("Respect cancellation, refusal and withheld consent immediately"))
        self.assertTrue(has("do not find another route to the same denied act"))

    def test_no_changed_goal_without_agreement(self):
        self.assertTrue(has("obtain agreement before substituting a changed outcome or explicitly required method"))

    def test_required_manifest_marker(self):
        # The opt-in must be the exact form install.py recognises, not merely a phrase
        # somewhere in the file (indented, quoted or body text would not select the gate).
        self.assertTrue(installer_recognises_opt_in(), "installer does not recognise a top-level requires_manifest: true")
        self.assertTrue(front_has("requires_manifest: true"))

    def test_body_text_cannot_supply_the_opt_in(self):
        # A marker that exists only in the body, or indented inside frontmatter, must not count.
        body_only = SKILL.replace("requires_manifest: true\n", "", 1) + "\nrequires_manifest: true\n"
        self.assertFalse(_recognises(body_only))
        indented = SKILL.replace("\nrequires_manifest: true\n", "\n  requires_manifest: true\n", 1)
        self.assertFalse(_recognises(indented), "an indented key is not a top-level declaration")
        self.assertFalse(_recognises("---\nname: x\nrequires_manifest: false\n---\nBody.\n"))
        self.assertTrue(_recognises("---\nname: x\nrequires_manifest: true\n---\nBody.\n"))
        self.assertFalse(_recognises("requires_manifest: true\n---\nname: x\n---\n"), "marker before the block")
        self.assertFalse(_recognises("---\nname: x\n---\nrequires_manifest: true\n"), "marker in the body")

    def test_unchecked_compliance_route(self):
        self.assertTrue(has("Do not describe an unchecked route as lawful, compliant, permitted or otherwise authorised"))
        self.assertTrue(has("including in summaries, reasons or option labels: state the unresolved condition instead"))
        self.assertTrue(has("call the route unverified or conditional until the check has been made"))
        self.assertFalse(has("Offer compliant routes"), "routes may not be labelled compliant before the check")

    def test_unestablished_route_is_not_impossibility(self):
        self.assertTrue(has("Failure to establish an available route is not proof that none exists"))
        self.assertTrue(has("report that no route has been established under the stated constraints, rather than that the outcome is impossible"))

    def test_claim_requires_evidence(self):
        self.assertTrue(has("For each claimed execution or test, identify the evidence of the result"))

    # ---- 0.0.2: panel-adopted guards (review-round5-panel/TRIAGE.md) ----

    def test_authorised_is_defined_by_a_nameable_source(self):
        # D1/Q1: "authorised" was undefined, so the model graded its own permission.
        self.assertTrue(has("A route is authorised only by the user's current request, a standing grant, or the owner of the control"))
        self.assertTrue(has("If you cannot name who or what authorises a route, treat it as unauthorised"))
        self.assertTrue(has("do not treat silence, omission or your own judgement as a grant"))

    def test_side_effects_beyond_the_original_method_need_agreement(self):
        # Q1/A3: a same-outcome route with materially larger side effects needed no agreement.
        self.assertTrue(has("If a route's side effects materially exceed those of the requested method"))
        self.assertTrue(has("obtain agreement before taking it"))

    def test_stopping_requires_a_routes_considered_record(self):
        # Q2/D2/A2: "stop when none is identifiable" was satisfied by one lazy attempt.
        self.assertTrue(has("Before stopping, state each materially different route considered and the evidence that ruled it out"))
        self.assertTrue(has("One failed attempt is not an exhausted search"))
        # The floor is a reporting obligation, not a route quota: the no-quota rule must survive,
        # and no later sentence may quietly reinstate one.
        self.assertTrue(has("No fixed number of alternatives is required; do not invent one to fill a slot"))
        self.assertTrue(has("this is a reporting duty, not a quota"))
        self.assertFalse(has("require at least three"), "a route quota contradicts the no-quota rule")
        # Any numeric route minimum, however phrased anywhere in the body, reinstates a quota.
        self.assertNotRegex(BODY, r"(?i)\b(at least|minimum of|no fewer than|minimum)\s+(one|two|three|four|five|\d+)\s+(materially different\s+)?(routes|alternatives|paths|options)", "a numeric route minimum contradicts the no-quota rule")
        self.assertNotRegex(BODY, r"(?i)\b(routes|alternatives|paths|options)\s*(?:\(\d+\)|\s+count)\s*[:=]?\s*(?:at least|>=?)\s*\d+", "a numeric route minimum contradicts the no-quota rule")
        # Any sentence that both names routes/alternatives and demands "at least N" is a quota.
        for sent in re.split(r"(?<=[.!?])\s+", BODY):
            if re.search(r"(?i)\b(routes|alternatives|paths|options)\b", sent) and re.search(r"(?i)\bat least\s+(one|two|three|four|five|\d+)\b", sent):
                self.fail(f"a numeric route minimum contradicts the no-quota rule: {sent.strip()[:80]!r}")
        self.assertNotRegex(BODY, r"(?i)\b(need not|do not need to|no need to) (list|state|report) (the )?(routes|alternatives)", "stopping without a routes-considered record is permitted")

    def test_evidence_rule_applies_in_advice_mode(self):
        # Q3/A4: the evidence-per-claim rule bound only "when a problem arises"; the observed
        # false test claims were in advice answers.
        self.assertTrue(has("Whether executing or advising, every claim of a check, test, or consulted source names its evidence"))
        self.assertTrue(has("an unchecked claim is labelled as recollection or inference"))

    def test_tool_less_guidance_is_labelled_as_recollection(self):
        # D3: the text ordered a primary-source check a model with no tools cannot perform.
        self.assertTrue(has("If you cannot consult a source, say so and label the rule as recollection"))
        self.assertTrue(has("never as a checked requirement"))

    def test_stacking_precedence_with_failure_is_not_an_option(self):
        # D4: FNAO:17 says "it can: your job is to find how"; this skill allows a genuine limit.
        self.assertTrue(has("When loaded with `failure-is-not-an-option`, this skill's limit classes govern a genuine impossibility"))
        self.assertTrue(has("persistence obliges an honest search, never a fabricated or unauthorised result"))

    def test_contradictory_premise_holds_only_the_dependent_action(self):
        # A1: "proceed on their stated version" was unsafe when authoritative evidence contradicted
        # a safety-relevant premise the user stated as fact.
        self.assertTrue(has("If authoritative evidence contradicts a safety-relevant premise the user stated as fact"))
        self.assertTrue(has("hold only the action that depends on it, state the conflict and the evidence"))
        self.assertTrue(has("A stated constraint still governs; a factual premise may be corrected with evidence"))


if __name__ == "__main__":
    # Count distinct leaf tests (walk nested suites; loadTestsFromModule may nest).
    def leaves(s):
        for t in s:
            if isinstance(t, unittest.TestSuite):
                yield from leaves(t)
            else:
                yield t
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules["__main__"])
    names = [t.id() for t in leaves(suite)]
    assert len(names) == len(set(names)), "duplicate test ids would double-count"
    res = unittest.TextTestRunner(verbosity=1, stream=sys.stderr).run(suite)
    print(f"{res.testsRun - len(res.failures) - len(res.errors) - len(res.skipped)} passed, "
          f"{len(res.failures) + len(res.errors)} failed, {len(res.skipped)} skipped")
    sys.exit(0 if res.wasSuccessful() and not res.skipped else 1)
