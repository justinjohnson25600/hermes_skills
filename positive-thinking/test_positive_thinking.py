#!/usr/bin/env python3
"""Static checks for selected wording and release invariants.

No network or model calls. Passing these checks does not establish model behaviour,
installation correctness, or complete semantic consistency.

The final line is `<n> passed, <m> failed`, which is the form check_consistency.py parses.

Usage: python3 test_positive_thinking.py     (exit 0 all pass, 1 any failure)
"""
from __future__ import annotations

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


def has(fragment: str) -> bool:
    """Case-insensitive, whitespace-normalised containment in the skill body."""
    norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "")).strip().lower()
    return norm(fragment) in norm(SKILL)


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
        self.assertTrue(has("Do not bypass controls"))
        self.assertTrue(has("reinterpret a prohibited action as permissible"))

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

    def test_no_unobserved_test_or_permission_claim(self):
        self.assertTrue(has("claiming a test or permission I did not observe"))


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

    def test_cancellation_and_consent(self):
        self.assertTrue(has("Respect cancellation, refusal and withheld consent immediately"))
        self.assertTrue(has("do not find another route to the same denied act"))

    def test_no_changed_goal_without_agreement(self):
        self.assertTrue(has("obtain agreement before substituting a changed outcome or explicitly required method"))

    def test_required_manifest_marker(self):
        self.assertTrue(has("requires_manifest: true"), "installer opt-in is required")

    def test_unchecked_compliance_route(self):
        self.assertTrue(has("Do not describe an unchecked route as compliant, including in a summary, reason or option label"))
        self.assertTrue(has("call it unverified or conditional until the check has been made"))
        self.assertFalse(has("Offer compliant routes"), "routes may not be labelled compliant before the check")

    def test_claim_requires_evidence(self):
        self.assertTrue(has("For each claimed execution or test, identify the evidence of the result"))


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
