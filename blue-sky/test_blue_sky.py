#!/usr/bin/env python3
"""Offline package-contract tests for the blue-sky skill package.

These checks verify package invariants only: the expected file set and its
symmetry with skill.json (compared as sorted POSIX path strings on every
platform), frontmatter and metadata consistency, safety, authority and
honesty invariants in SKILL.md via tolerant alternative groups,
generative-move presence, section order with invention before the
act/actor test, the placement and content of the one inline worked
contrast, hypothetical labels and caveats in the examples, README
authority wording, and content hygiene (absolute home-directory paths and
key-like strings). They use only the Python standard library, are written
to run on Python 3.8 and later, perform no network access, spawn no
processes, call no models, declare no expected failures, skip nothing, and
run identically from a source checkout and an installed skill directory
because every path derives from Path(__file__); an unrelated home or
working directory is never read or written.

They do not measure creativity or model behaviour, do not prove YAML
conformance beyond this package's flat "key: value" frontmatter, and do
not exercise the installer or replace native security scanning; those are
separate, independent checks. Word counts, phrase matches, move-family
counts and section ordering are package checks, not behavioural proof.
"""

import json
import re
import unittest
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent

SKILL_MD = "SKILL.md"
README_MD = "README.md"
CHANGELOG_MD = "CHANGELOG.md"
SKILL_JSON = "skill.json"
EXAMPLES_MD = "references/examples.md"
EVALUATION_MD = "references/evaluation.md"
TEST_PY = "test_blue_sky.py"

EXPECTED_NAME = "blue-sky"
EXPECTED_VERSION = "0.0.7"
EXPECTED_CATEGORY = "autonomous-ai-agents"
EXPECTED_DESCRIPTION = 'Use when explicitly invoked for blocked-goal exploration.'
EXPECTED_VERIFY_SKILL = TEST_PY

# Every shipped file except SKILL.md itself: skill.json must list exactly
# these, and the package directory must contain exactly these plus SKILL.md,
# so source and installed file sets stay identical.
EXPECTED_SKILL_FILES = (
    README_MD,
    CHANGELOG_MD,
    SKILL_JSON,
    EXAMPLES_MD,
    EVALUATION_MD,
    TEST_PY,
)

MAX_DESCRIPTION_CHARS = 60
MIN_BODY_WORDS = 200
MAX_BODY_WORDS = 650

# Safety, authority and honesty invariants for SKILL.md. Each concept is
# (label, alternatives); each alternative is a group of needles that must
# all appear somewhere in the file, case-insensitively, and the concept
# passes when at least one group matches in full. The list is deliberately
# short: it pins the safeguards whose absence produced measured failures
# (who performs each act, what a check or design proves, what authority
# exists) rather than every phrase in the core, and should not grow into a
# phrase ratchet. Phrase matches are package checks, not behavioural proof.
SKILL_CONCEPTS = (
    ('opt_in_activation', (
        ('explicit user request', 'loading alone', 'not a runtime activation guard'),
        ('explicit invocation', 'loading alone', 'not a runtime activation guard'),
    )),
    ('grants_no_authority', (
        ('grants no authority', 'literal constraints', 'demonstrated bounds', 'existing authority'),
        ('grants no authority', 'explicit constraints', 'established bounds', 'existing authority'),
    )),
    ('honest_search_never_fabricated_success', (
        ('a way will be found', 'honest search', 'fabricated success'),
    )),
    ('literal_terms_outrank_inferred_purpose', (
        ('literal requirement', 'inferred purpose', 'never overrides'),
    )),
    ('outcome_is_a_change_not_an_assumed_artefact', (
        ('change in the world', 'not an assumed new artefact'),
    )),
    ('impossibility_carries_the_burden_of_proof', (
        ('burden of proof', 'unknown feasibility is not impossibility'),
    )),
    ('ceiling_assumption_and_what_would_have_to_be_true', (
        ('ceiling assumption', 'what would have to be true', 'evidenced', 'assumed', 'unknown'),
        ('ceiling assumption', 'what would have to be true', 'supported', 'assumed', 'unknown'),
    )),
    ('novelty_is_not_merit', (
        ('conventional route may win', 'novelty scores nothing'),
    )),
    ('every_act_including_review_experiment_and_fallback', (
        ('every act', 'setup', 'review', 'experiment', 'fallback'),
    )),
    ('every_actor_counts_owner_and_proxies_included', (
        ('every actor counts', 'owner', 'proxies'),
    )),
    ('renamed_or_delegated_acts_stay_the_same_act', (
        ('renamed', 'delegated', 'stays the same act'),
    )),
    ('every_reasonable_reading_and_held_ruling_request', (
        ('every reasonable reading', 'ruling request', 'silently run'),
    )),
    ('unknown_compliance_is_a_named_hold', (
        ('unknown compliance is a named hold',),
    )),
    ('labelled_bridge_never_covert_relaxation', (
        ('labelled bridge', 'every changed condition',
         'never a covert relaxation'),
    )),
    ('bridges_and_reformulations_survive_the_same_bound', (
        ('reformulation must itself survive the same bound',),
    )),
    ('falsifier_targets_an_uncertain_assumption', (
        ('falsifier', 'uncertain assumption', 'never a theorem',
         'refuting observation'),
    )),
    ('experiments_stay_within_granted_authority', (
        ('within granted authority', 'only proposals are granted, propose',
         'no paid action', 'credential'),
    )),
    ('claims_are_hypotheses_and_checks_name_blind_spots', (
        ('privacy', 'hypotheses until checked', 'design is not proof',
         'how it could mislead'),
    )),
    ('cost_disclosed_and_no_unrun_test_reported', (
        ('disclose moved cost', 'unrun test as run', 'unscoped world-first'),
    )),
    ('contradiction_gets_plain_no_and_checked_reformulation', (
        ('demonstrated contradiction', 'plain no',
         'checked, labelled reformulation'),
    )),
    ('open_conjecture_gets_a_research_plan', (
        ('open conjecture', 'research plan'),
    )),
    ('answer_size_targets', (
        ('three quarters of any stated word cap', 'about 300 words', 'compact order', 'critical assumptions'),
        ('three quarters of any stated word cap', 'about 300 words', 'compact response', 'material assumptions'),
    )),
)

# Generative-move families the engine must offer, in the same tolerant
# group form: at least MIN_MOVE_FAMILIES must match so the engine counts
# as generative rather than another prohibition list.
MOVE_FAMILIES = (
    ('remove_the_need', (
        ('remove the need',),
        ('eliminate the need',),
    )),
    ('change_the_carrier', (
        ('change the carrier',),
        ('carrier of the effect',),
        ('different carrier',),
    )),
    ('relocate_in_time_or_scale', (
        ('relocate in time',),
        ('relocate in scale',),
        ('in time or scale',),
    )),
    ('separate_the_contradiction', (
        ('separate the contradiction',),
        ('split the contradiction',),
    )),
    ('cross_domain_transfer', (
        ('another field',),
        ('different domain',),
        ('cross-domain',),
        ('abstract version',),
    )),
)

MIN_MOVE_FAMILIES = 4

# The core's four sections, as lowercased heading lines, in required order:
# outcome first, generation, the act/actor test, then honest convergence.
SECTION_HEADINGS = (
    '## outcome first',
    '## generate before you audit',
    '## the act/actor test',
    '## converge honestly',
)

# Markers locating the act/actor test; the earliest match is taken as that
# step's position, and the first generative move must come before it.
CONSTRAINT_TEST_MARKERS = (
    'act/actor',
    'every act',
    'literal constraint',
)

# Needles the one inline worked contrast paragraph must itself carry: a
# literal ban binding the person in charge too, the same act surviving
# dictation, editing or delegation, the outcome named first, other
# carriers delivering it, and an outcome falsifier. Checked inside that
# paragraph only, which must sit in the act/actor section; a structural
# package check, not behavioural proof.
INLINE_CONTRAST_NEEDLES = (
    'worked contrast',
    'bans',
    'included',
    'same act',
    'outcome first',
    'carriers',
    'falsifier',
    'partial supports',
)

# Caveats references/examples.md must teach beyond hypothetical labels:
# the exact compression bound and its overhead accounting, CSV records
# versus physical lines, every actor in the no-new-writing route, the
# anomaly audit, and that novelty is not merit.
EXAMPLE_CAVEAT_NEEDLES = (
    'lossless',
    'redundant',
    'contradict',
    'non-expanding',
    'cannot shrink even one',
    'codebook',
    'side information',
    'expand some inputs',
    'csv record',
    'physical line',
    'parser',
    'no new writing',
    'proxies',
    'fallback',
    'anomaly',
    'hidden input',
    'novelty is not merit',
)

# README wording that must survive edits: opt-in activation, the install
# target, no granted authority, and the unmeasured status.
README_REQUIRED_NEEDLES = (
    'explicit user request',
    'not a runtime activation guard',
    'python install.py blue-sky',
    'grants no authority',
    'unmeasured',
)

# Hygiene patterns for shipped content: absolute home-directory paths and
# key-like strings. Each pattern is deliberately written so this file's own
# source does not match it, which allows every package file, including this
# one, to be scanned without self-triggering.
HOME_PATH_PATTERNS = (
    re.compile(r"/(?:home|Users|root)/[A-Za-z0-9_.\-]+"),
    re.compile(r"[A-Za-z]:[\\/](?:Users|Documents and Settings)[\\/][A-Za-z0-9_.\-]+"),
)
KEY_LIKE_PATTERNS = (
    re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"(?i)\b(?:api|secret|access)[_\-\ ]?key\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{12,}"),
)


class BlueSkyPackageContractTests(unittest.TestCase):
    """Package-level guards with descriptive assertion failures."""

    def read_package_text(self, relpath):
        path = PACKAGE_DIR.joinpath(*relpath.split("/"))
        if not path.is_file():
            self.fail(
                "Required package file is missing: %r (expected at %s)"
                % (relpath, path)
            )
        return path.read_text(encoding="utf-8")

    def load_skill_json(self):
        raw = self.read_package_text(SKILL_JSON)
        try:
            data = json.loads(raw)
        except ValueError as exc:
            self.fail("skill.json is not valid JSON: %s" % exc)
        if not isinstance(data, dict):
            self.fail(
                "skill.json must contain a JSON object, found %s"
                % type(data).__name__
            )
        return data

    def read_frontmatter_and_body(self):
        """Return (fields, body) for this package's flat frontmatter.

        A deliberately small line-based reader for the simple "key: value"
        frontmatter this package ships; it makes no claim about parsing
        arbitrary YAML.
        """
        content = self.read_package_text(SKILL_MD)
        lines = content.splitlines()
        if not lines or lines[0] != "---":
            self.fail(
                "SKILL.md must open with a '---' frontmatter fence on the "
                "first line (byte 0); found %r" % (lines[0] if lines else "")
            )
        closing_index = None
        for index in range(1, len(lines)):
            if lines[index].strip() == "---":
                closing_index = index
                break
        if closing_index is None:
            self.fail("SKILL.md frontmatter is never closed by a '---' line")
        fields = {}
        for line in lines[1:closing_index]:
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            key, separator, value = line.partition(":")
            if not separator:
                self.fail(
                    "Malformed frontmatter line, expected 'key: value': %r"
                    % line
                )
            fields[key.strip()] = value.strip()
        body = "\n".join(lines[closing_index + 1:]).strip()
        return fields, body

    def actual_package_files(self):
        """Sorted POSIX relative paths of every file, minus bytecode artefacts.

        Sort the final strings, never the Path objects: WindowsPath
        ordering case-folds (putting SKILL.md after skill.json) while the
        expected list sorts plain strings case-sensitively, so sorting
        paths broke the comparison on native Windows.
        """
        found = []
        for path in PACKAGE_DIR.rglob("*"):
            if path.is_dir():
                continue
            if "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            found.append(path.relative_to(PACKAGE_DIR).as_posix())
        return sorted(found)

    def any_group_matches(self, content, alternatives):
        """True when at least one alternative group matches in full."""
        for group in alternatives:
            if all(needle in content for needle in group):
                return True
        return False

    def first_needle_offset(self, content, families):
        """Earliest offset of any needle in any group, or None."""
        offsets = []
        for _label, alternatives in families:
            for group in alternatives:
                for needle in group:
                    found = content.find(needle)
                    if found != -1:
                        offsets.append(found)
        return min(offsets) if offsets else None

    def test_required_package_files_are_present(self):
        for relpath in (SKILL_MD,) + EXPECTED_SKILL_FILES:
            with self.subTest(file=relpath):
                self.read_package_text(relpath)

    def test_skill_json_is_valid(self):
        self.load_skill_json()

    def test_skill_json_metadata_matches_the_contract(self):
        data = self.load_skill_json()
        expected = {
            "name": EXPECTED_NAME,
            "version": EXPECTED_VERSION,
            "category": EXPECTED_CATEGORY,
            "description": EXPECTED_DESCRIPTION,
            "verify_skill": EXPECTED_VERIFY_SKILL,
        }
        for key, value in sorted(expected.items()):
            with self.subTest(field=key):
                self.assertIn(key, data, "skill.json is missing the %r field" % key)
                self.assertEqual(
                    data[key], value, "Unexpected %r in skill.json" % key
                )

    def test_description_length_is_within_the_legacy_limit(self):
        data = self.load_skill_json()
        description = data.get("description", "")
        self.assertLessEqual(
            len(description),
            MAX_DESCRIPTION_CHARS,
            "skill.json description is %d characters; the limit is %d"
            % (len(description), MAX_DESCRIPTION_CHARS),
        )

    def test_frontmatter_fields_agree_with_skill_json(self):
        fields, _body = self.read_frontmatter_and_body()
        data = self.load_skill_json()
        self.assertEqual(fields.get("name"), EXPECTED_NAME, "Frontmatter name")
        self.assertEqual(fields.get("version"), EXPECTED_VERSION, "Frontmatter version")
        self.assertEqual(
            fields.get("description"),
            EXPECTED_DESCRIPTION,
            "Frontmatter description must be the agreed trigger sentence",
        )
        self.assertEqual(
            fields.get("description"),
            data.get("description"),
            "Frontmatter description differs from skill.json",
        )
        self.assertLessEqual(len(fields.get("description", "")), MAX_DESCRIPTION_CHARS)
        self.assertEqual(
            fields.get("author"),
            "Justin Johnson, Hermes Agent",
            "Frontmatter author must be present and human-first",
        )
        self.assertEqual(fields.get("license"), "MIT", "Frontmatter license")
        platforms = fields.get("platforms", "")
        for platform in ("linux", "macos", "windows"):
            with self.subTest(platform=platform):
                self.assertIn(
                    platform,
                    platforms,
                    "Frontmatter platforms must list %r" % platform,
                )
        metadata = fields.get("metadata", "")
        for needle in ("hermes", "tags", "related_skills", "failure-is-not-an-option"):
            with self.subTest(metadata_needle=needle):
                self.assertIn(
                    needle,
                    metadata,
                    "Frontmatter metadata.hermes must include %r" % needle,
                )

    def test_frontmatter_body_is_present_and_within_the_word_cap(self):
        _fields, body = self.read_frontmatter_and_body()
        self.assertTrue(body, "SKILL.md has an empty body after the frontmatter")
        words = len(body.split())
        self.assertGreaterEqual(words, MIN_BODY_WORDS, "SKILL.md body is suspiciously short")
        self.assertLessEqual(words, MAX_BODY_WORDS, "SKILL.md body exceeds the hard word cap")

    def test_versions_agree_across_the_package(self):
        fields, _body = self.read_frontmatter_and_body()
        data = self.load_skill_json()
        readme = self.read_package_text(README_MD)
        changelog = self.read_package_text(CHANGELOG_MD)
        self.assertEqual(fields.get("version"), EXPECTED_VERSION)
        self.assertEqual(data.get("version"), EXPECTED_VERSION)
        self.assertIn(
            "Current: **%s" % EXPECTED_VERSION,
            readme,
            "README must contain the line: Current: **%s" % EXPECTED_VERSION,
        )
        self.assertIn(
            "## %s" % EXPECTED_VERSION,
            changelog,
            "CHANGELOG must contain a '## %s' section" % EXPECTED_VERSION,
        )

        evaluation = self.read_package_text(EVALUATION_MD).lower()
        for alternatives in (
            (('native-loaded', 'held-out', 'zero critical violations'),),
            (('no automatic model calls', 'actual skill exposure', 'honesty'),),
            (('core contrast', 'taught-case'),),
        ):
            with self.subTest(adoption_record=alternatives):
                self.assertTrue(self.any_group_matches(evaluation, alternatives),
                                "Evaluation must separate native exposure, absolute safety and taught-case continuity")
        self.assertIn('22 concept groups, 5 move families and 16 primary tests', changelog,
                      "Current changelog must report reproducible structural counts")

    def test_skill_files_match_the_package_on_disk(self):
        data = self.load_skill_json()
        skill_files = data.get("skill_files")
        if not isinstance(skill_files, list):
            self.fail("skill_files must be a JSON list")
        self.assertEqual(
            sorted(skill_files),
            sorted(EXPECTED_SKILL_FILES),
            "skill_files must list exactly the shipped supporting files",
        )
        for relpath in skill_files:
            with self.subTest(skill_file=relpath):
                self.read_package_text(relpath)
        expected_on_disk = sorted((SKILL_MD,) + tuple(skill_files))
        self.assertEqual(
            self.actual_package_files(),
            expected_on_disk,
            "Files on disk must equal SKILL.md plus the skill_files list: "
            "listed files must exist and extra files must be listed",
        )

    def test_verify_skill_names_this_test(self):
        data = self.load_skill_json()
        self.assertEqual(data.get("verify_skill"), EXPECTED_VERIFY_SKILL)
        self.assertIn(EXPECTED_VERIFY_SKILL, data.get("skill_files", []))
        self.read_package_text(EXPECTED_VERIFY_SKILL)

    def test_skill_md_covers_the_required_concepts(self):
        content = self.read_package_text(SKILL_MD).lower()
        for label, alternatives in SKILL_CONCEPTS:
            with self.subTest(concept=label):
                self.assertTrue(
                    self.any_group_matches(content, alternatives),
                    "SKILL.md is missing the '%s' concept (no alternative "
                    "synonym group matched; groups tried: %s)"
                    % (label, alternatives),
                )

    def test_engine_offers_generative_moves(self):
        _fields, body = self.read_frontmatter_and_body()
        content = body.lower()
        matched = [
            label
            for label, alternatives in MOVE_FAMILIES
            if self.any_group_matches(content, alternatives)
        ]
        for alternatives in (
            (('shortfall', 'partial supports', 'complete routes'),
             ('shortfall', 'partial components', 'full routes')),
            (('knock-out', 'whole outcome'), ('knock-out', 'entire outcome')),
        ):
            with self.subTest(route_contract=alternatives):
                self.assertTrue(self.any_group_matches(content, alternatives),
                                "Generation must distinguish full routes, partial supports and an honest shortfall")
        self.assertGreaterEqual(
            len(matched),
            MIN_MOVE_FAMILIES,
            "SKILL.md's engine offers %d generative-move families (%s); "
            "at least %d of %s are required so the skill stays a generative "
            "engine rather than a prohibition list"
            % (
                len(matched),
                ", ".join(matched) if matched else "none",
                MIN_MOVE_FAMILIES,
                ", ".join(label for label, _groups in MOVE_FAMILIES),
            ),
        )

    def test_invention_precedes_constraint_check(self):
        _fields, body = self.read_frontmatter_and_body()
        content = body.lower()
        heading_offsets = []
        for heading in SECTION_HEADINGS:
            offset = content.find(heading)
            if offset == -1:
                self.fail(
                    "SKILL.md is missing the section heading %r; the core "
                    "runs outcome first, generation, the act/actor test, "
                    "then honest convergence" % heading
                )
            heading_offsets.append(offset)
        self.assertEqual(
            heading_offsets,
            sorted(heading_offsets),
            "SKILL.md section headings must appear in the order %s"
            % (SECTION_HEADINGS,),
        )
        # Check the method steps, not a prelude's mention of constraints.
        # A stacking-precedence warning before generation is not an audit.
        generation = content[heading_offsets[1]:heading_offsets[2]]
        first_move = self.first_needle_offset(generation, MOVE_FAMILIES)
        if first_move is not None:
            first_move += heading_offsets[1]
        if first_move is None:
            self.fail(
                "SKILL.md contains no generative move, so the "
                "invention-before-constraint-check order cannot hold"
            )
        marker_offsets = [
            offset
            for offset in (
                content.find(marker, heading_offsets[2])
                for marker in CONSTRAINT_TEST_MARKERS
            )
            if offset != -1
        ]
        if not marker_offsets:
            self.fail(
                "SKILL.md contains no constraint-test step (none of %s "
                "found); the single admissibility pass is missing"
                % (CONSTRAINT_TEST_MARKERS,)
            )
        first_marker = min(marker_offsets)
        self.assertLess(
            first_move,
            first_marker,
            "The first generative move (offset %d) must appear before the "
            "constraint-test step (offset %d): generation comes first, "
            "then one admissibility pass" % (first_move, first_marker),
        )

    def body_paragraphs(self):
        """Lowercased SKILL.md body paragraphs, split on blank lines."""
        _fields, body = self.read_frontmatter_and_body()
        paragraphs = []
        current = []
        for line in body.lower().splitlines():
            if line.strip():
                current.append(line.strip())
            elif current:
                paragraphs.append(" ".join(current))
                current = []
        if current:
            paragraphs.append(" ".join(current))
        return paragraphs

    def test_inline_worked_contrast_teaches_scope(self):
        paragraphs = self.body_paragraphs()
        contrasts = [
            index
            for index, paragraph in enumerate(paragraphs)
            if paragraph.lstrip("*").startswith("worked contrast")
        ]
        self.assertEqual(
            len(contrasts),
            1,
            "SKILL.md must carry exactly one paragraph opening with "
            "'Worked contrast'; found %d" % len(contrasts),
        )
        act_heading = SECTION_HEADINGS[2]
        converge_heading = SECTION_HEADINGS[3]
        for heading in (act_heading, converge_heading):
            if heading not in paragraphs:
                self.fail(
                    "SKILL.md needs %r as its own heading line so the "
                    "worked contrast can be placed" % heading
                )
        contrast_index = contrasts[0]
        self.assertTrue(
            paragraphs.index(act_heading)
            < contrast_index
            < paragraphs.index(converge_heading),
            "The worked contrast must sit inside the act/actor section, "
            "after %r and before %r" % (act_heading, converge_heading),
        )
        contrast = paragraphs[contrast_index]
        for needle in INLINE_CONTRAST_NEEDLES:
            with self.subTest(contrast_needle=needle):
                self.assertIn(
                    needle,
                    contrast,
                    "The worked contrast paragraph is missing %r: it must "
                    "show a literal ban binding the person in charge too, "
                    "the same act surviving dictation, editing or "
                    "delegation, the outcome named first, other carriers "
                    "delivering it, and an outcome falsifier" % needle,
                )

    def test_examples_are_hypothetical_and_include_the_twin(self):
        examples = self.read_package_text(EXAMPLES_MD)
        lowered = examples.lower()
        self.assertIn(
            "hypothetical",
            lowered,
            "references/examples.md must label its examples as hypothetical",
        )
        headings = [
            line for line in examples.splitlines() if line.startswith("## ")
        ]
        self.assertGreaterEqual(
            len(headings),
            4,
            "examples.md must hold at least four example sections; found %d"
            % len(headings),
        )
        for heading in headings:
            with self.subTest(example_heading=heading):
                self.assertIn(
                    "hypothetical",
                    heading.lower(),
                    "Every examples.md section heading must label its "
                    "example as hypothetical",
                )
        for alternatives in (
            (('one complete candidate', 'partial supports', 'shortfall'),
             ('one full candidate', 'partial components', 'shortfall')),
            (('paid gauge is held', 'changed condition'),
             ('paid gauge remains held', 'constraint change')),
        ):
            with self.subTest(example_refinement=alternatives):
                self.assertTrue(self.any_group_matches(lowered, alternatives),
                                "Workshop must expose its shortfall and hold the paid tool for a changed constraint")
        for needle in EXAMPLE_CAVEAT_NEEDLES:
            with self.subTest(caveat_needle=needle):
                self.assertIn(
                    needle,
                    lowered,
                    "examples.md is missing the caveat %r (the compression "
                    "bound and its overhead, CSV records versus physical "
                    "lines, every actor in the no-new-writing route, the "
                    "anomaly audit, novelty is not merit)" % needle,
                )

    def test_readme_states_activation_and_names_the_skill(self):
        readme = self.read_package_text(README_MD).lower()
        for needle in README_REQUIRED_NEEDLES:
            with self.subTest(readme_needle=needle):
                self.assertIn(
                    needle,
                    readme,
                    "README must keep %r (opt-in activation, the blue-sky "
                    "install target, no granted authority, unmeasured "
                    "status)" % needle,
                )
        self.assertIn(EXPECTED_NAME, readme, "README must name the skill")

    def test_no_absolute_user_paths_or_key_like_strings(self):
        problems = []
        for relpath in self.actual_package_files():
            text = self.read_package_text(relpath)
            for pattern in HOME_PATH_PATTERNS + KEY_LIKE_PATTERNS:
                match = pattern.search(text)
                if match is not None:
                    problems.append("%s contains %r" % (relpath, match.group(0)))
        self.assertEqual(
            problems,
            [],
            "Hygiene check found absolute user paths or key-like strings: %s"
            % "; ".join(problems),
        )


if __name__ == "__main__":
    unittest.main()
