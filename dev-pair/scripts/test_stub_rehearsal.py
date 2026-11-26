"""Offline regression guards for the free rehearsal helper; no model calls."""
from pathlib import Path
import os
import runpy
import subprocess
import sys
import unittest

SCRIPT=Path(__file__).with_name('stub_rehearsal.py')

class StubRehearsalTests(unittest.TestCase):
    def test_canned_verdict_starts_on_its_own_line(self):
        modes=runpy.run_path(str(SCRIPT),run_name='stub_definition')['MODE_VERDICT']
        for mode in ('review','verify','critique','alt','followup'):
            with self.subTest(mode=mode):
                self.assertTrue(any(line.startswith('VERDICT: ') for line in modes[mode].splitlines()),mode)

    def test_help_formats_windows_environment_name(self):
        env={k:v for k,v in os.environ.items() if k not in ('PYTHONPATH','PYTHONHOME')}
        env['PYTHONIOENCODING']='utf-8'
        result=subprocess.run([sys.executable,str(SCRIPT),'--help'],env=env,capture_output=True,
            text=True,encoding='utf-8',timeout=10)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn('%LOCALAPPDATA%',result.stdout)

if __name__=='__main__':unittest.main()
