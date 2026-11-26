#!/usr/bin/env python3
"""Offline contract tests for the quality-guard 1.0.x gate (Python 3.8+, stdlib only).

Pins the behaviour contracts of scripts/quality_gate.py as landed in 1.0.7:
  - exit 0 / JSON pass=true only for a well-formed, filled footer
  - blank/placeholder/bold/bracket footers BLOCK (they are not evidence)
  - tier gating: footer required at tier 3, optional below
  - unreadable artefacts block; JSON is valid on every path
The 0.1.x receipt/readiness contracts were retired with the 0.1.x gate.
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / 'scripts' / 'quality_gate.py'
GOOD = 'Verified: local fixture executed\nUnverified: none\nAssumptions: none\n'


def gate(tmp: Path, response_text: str, *extra: str) -> tuple[int, dict]:
    r = tmp / 'response.md'
    r.write_text(response_text, encoding='utf-8')
    args = [sys.executable, str(HELPER), '--response', str(r), '--json', *extra]
    p = subprocess.run(args, capture_output=True, timeout=30, cwd=str(tmp))
    assert b'Traceback' not in p.stderr, p.stderr.decode('utf-8', 'replace')
    return p.returncode, json.loads(p.stdout.decode('utf-8'))


class FooterContracts(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='qg17-'))

    def test_good_footer_passes(self):
        rc, o = gate(self.tmp, GOOD)
        self.assertEqual((rc, o['pass'], o['blocking']), (0, True, 0))

    def test_blank_verified_blocks(self):
        rc, o = gate(self.tmp, GOOD.replace('local fixture executed', '   '))
        self.assertEqual((rc, o['pass']), (1, False))
        self.assertIn('footer-unfilled', [f['check'] for f in o['findings']])

    def test_placeholder_blocks(self):
        rc, o = gate(self.tmp, GOOD.replace('local fixture executed', '<actions taken>'))
        self.assertEqual((rc, o['pass']), (1, False))

    def test_bracket_template_blocks(self):
        rc, o = gate(self.tmp, GOOD.replace('local fixture executed', '[insert actions]'))
        self.assertEqual((rc, o['pass']), (1, False))

    def test_bold_labels_block(self):
        rc, o = gate(self.tmp, GOOD.replace('Verified:', '**Verified:**'))
        self.assertEqual((rc, o['pass']), (1, False))

    def test_missing_footer_blocks_at_tier3(self):
        rc, o = gate(self.tmp, 'no footer at all\n')
        self.assertEqual((rc, o['pass']), (1, False))
        self.assertIn('footer-missing', [f['check'] for f in o['findings']])

    def test_footer_optional_below_tier3(self):
        rc, o = gate(self.tmp, 'no footer at all\n', '--tier', '2')
        self.assertEqual((rc, o['pass'], o['blocking']), (0, True, 0))

    def test_long_divider_does_not_hang(self):
        # FOOTER_LOOSE used to backtrack exponentially on a long decorative
        # run that never reaches "Verified:" (a "# ----..." comment divider),
        # hanging the gate on legitimate input. The suite's 30s subprocess
        # timeout turns any recurrence into a hard failure.
        divider = "# " + "-" * 90 + "\n"
        rc, o = gate(self.tmp, divider * 3 + 'no footer at all\n')
        self.assertEqual((rc, o['pass']), (1, False))
        self.assertIn('footer-missing', [f['check'] for f in o['findings']])

        art = self.tmp / 'handoff.md'
        art.write_text(divider + 'internal notes\n' + divider, encoding='utf-8')
        rc, o = gate(self.tmp, GOOD, '--artefact', str(art))
        self.assertEqual((rc, o['pass'], o['blocking']), (0, True, 0))

    def test_unreadable_artifact_blocks(self):
        rc, o = gate(self.tmp, GOOD, '--artefact', str(self.tmp / 'nope.txt'))
        self.assertEqual((rc, o['pass']), (1, False))
        self.assertIn('unreadable', [f['check'] for f in o['findings']])

    def test_response_cjk_drift_blocks(self):
        # 1.0.3: --response prose is scanned for the full drift range, not
        # just --artefact. A drifted reply is a defect even when the footer
        # is well-formed (field-verified gap: response-only runs passed
        # prose the artefact path would have blocked).
        drifted = GOOD.replace('none\n', 'none — 检查\n', 1)
        rc, o = gate(self.tmp, drifted)
        self.assertEqual((rc, o['pass']), (1, False))
        hits = [f for f in o['findings'] if f['check'] == 'cjk-drift']
        self.assertTrue(hits)
        self.assertEqual(hits[0]['where'], 'response')

    def test_response_quoted_cjk_not_flagged(self):
        # Quoted/fenced regions are stripped first: user text or code quoted
        # in a reply is not the model's own drift, and flagging it would
        # manufacture findings.
        quoted = GOOD + '\nUser said: `检查` verbatim.\n'
        rc, o = gate(self.tmp, quoted)
        self.assertEqual((rc, o['pass'], o['blocking']), (0, True, 0))

    def test_artefact_cjk_drift_still_blocks(self):
        # The artefact path keeps its full-range scan after the shared
        # helper extraction; a full-width space is outside the narrow class.
        art = self.tmp / 'client.html'
        art.write_text('<p>OK</p>\u3000\n', encoding='utf-8')
        rc, o = gate(self.tmp, GOOD, '--artefact', str(art))
        self.assertEqual((rc, o['pass']), (1, False))
        hits = [f for f in o['findings'] if f['check'] == 'cjk-drift']
        self.assertTrue(hits)
        self.assertEqual(hits[0]['where'], 'client.html')


if __name__ == '__main__':
    unittest.main(verbosity=1)
