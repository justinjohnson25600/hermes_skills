#!/usr/bin/env python3
"""Regression tests for opt-in complete-package installations; fake homes only.

Covers what the installer must preserve and what it may truthfully report:
no failure exposes or alters an active copy, "already installed" means exact
inventory and bytes, and a dry run states the destination decision it skips.
"""
import contextlib, hashlib, importlib.util, io, json, os, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
HERE=Path(__file__).resolve().parent
_spec=importlib.util.spec_from_file_location('installer',HERE/'install.py')
installer=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(installer)

def capture(func,*a,**k):
 out=io.StringIO()
 with contextlib.redirect_stdout(out):rc=func(*a,**k)
 return rc,out.getvalue()

class ManifestInstall(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(prefix='required-manifest-',dir=os.getenv('TMPDIR'))
  self.addCleanup(self.tmp.cleanup)
  self.home=Path(self.tmp.name)/'home'; self.home.mkdir()
  self.target=self.home/'skills'/'test-category'/'sample'
  self.skill='---\nname: sample\nrequires_manifest: true\n---\nTest.\n'
  self.manifest={'name':'sample','category':'test-category','skill_files':['README.md','skill.json','test.py'],'verify_skill':'test.py'}
  self.files={'sample/SKILL.md':self.skill,'sample/README.md':'documentation','sample/test.py':'print("verify ran")\n'}
  self.seal()
 def seal(self):
  self.manifest['sha256']={n:hashlib.sha256(self.files['sample/'+n].encode()).hexdigest() for n in ('SKILL.md','README.md','test.py')}
  self.files['sample/skill.json']=json.dumps(self.manifest)
 def run_install(self,dry=False,verify=True):
  env=patch.dict(os.environ,{'HERMES_HOME':str(self.home)})
  fetch=patch.object(installer,'fetch',side_effect=lambda name,quiet=False:self.files.get(name))
  with env,fetch:return capture(installer.install,'sample',dry,verify)
 def snapshot(self):
  return {str(p.relative_to(self.home)):p.read_bytes() for p in sorted(self.home.rglob('*')) if p.is_file()}
 def install_good_copy(self):
  self.target.mkdir(parents=True,exist_ok=True)
  for n in ('SKILL.md','README.md','skill.json','test.py'):(self.target/n).write_bytes(self.files['sample/'+n].encode())
 def assert_failed_untouched(self,rc,out):
  self.assertNotEqual(rc,0,out)
  # The staged copy may legitimately pass; that must never read as the active copy being verified or installed.
  self.assertNotIn('the skill is installed but not proven working',out,'staged failure reported as an installed skill')
  self.assertNotIn('verified complete skill installed',out,'a refused install claimed success')
  self.assertNotIn('an identical package is already installed',out,'a differing copy was reported identical')
  self.assertEqual(self.snapshot(),self.before,'a failure changed the Hermes home')
 def begin(self):self.before=self.snapshot()
 # --- an existing active copy survives every failure mode -----------------
 def test_existing_copy_survives_missing_manifest(self):
  self.install_good_copy();self.begin();del self.files['sample/skill.json']
  rc,out=self.run_install();self.assert_failed_untouched(rc,out);self.assertIn('invalid or incomplete manifest',out)
 def test_existing_copy_survives_missing_support_file(self):
  self.install_good_copy();self.begin();del self.files['sample/README.md']
  rc,out=self.run_install();self.assert_failed_untouched(rc,out);self.assertIn('MISSING required skill file: README.md',out)
 def test_existing_copy_survives_hash_mismatch(self):
  self.install_good_copy();self.begin();self.files['sample/README.md']='tampered bytes'
  rc,out=self.run_install();self.assert_failed_untouched(rc,out);self.assertIn('hashes missing or mismatched',out)
 def test_existing_copy_survives_failing_verifier(self):
  self.install_good_copy();self.begin()
  self.files['sample/test.py']='raise SystemExit(3)\n';self.seal()  # self-consistent hashes, so the run reaches the verifier
  rc,out=self.run_install();self.assert_failed_untouched(rc,out)
  self.assertIn('VERIFY FAILED — the staged copy did not pass',out);self.assertIn('staged verification failed; no active copy changed',out)
 def test_existing_copy_survives_no_verify(self):
  self.install_good_copy();self.begin()
  rc,out=self.run_install(verify=False);self.assert_failed_untouched(rc,out)
 def test_user_modified_copy_is_never_overwritten(self):
  self.install_good_copy();(self.target/'SKILL.md').write_text('---\nname: sample\n---\nMy edits.\n');self.begin()
  rc,out=self.run_install();self.assert_failed_untouched(rc,out);self.assertIn('existing copy differs',out);self.assertIn('preserve it and review',out)
 def test_shadow_in_another_category_is_preserved(self):
  shadow=self.home/'skills'/'other-category'/'sample'/'SKILL.md';shadow.parent.mkdir(parents=True);shadow.write_text('SHADOW');self.begin()
  rc,out=self.run_install();self.assert_failed_untouched(rc,out);self.assertIn('could shadow this package',out)
 # --- "already installed" must mean exact identity -------------------------
 def test_identical_reinstall_is_a_no_op(self):
  self.install_good_copy();self.begin()
  rc,out=self.run_install();self.assertEqual(rc,0,out);self.assertIn('an identical package is already installed',out);self.assertEqual(self.snapshot(),self.before)
 def test_same_text_different_bytes_is_not_identical(self):
  # Same text, different bytes: the package README has no trailing newline, so CRLF vs LF
  # cannot be used here. Instead overwrite the package so its README ends in LF, then
  # install a copy whose README ends in CRLF. read_text() sees both as the same text;
  # only a byte comparison can tell them apart.
  self.files['sample/README.md']='documentation\n';self.seal()
  self.install_good_copy();(self.target/'README.md').write_bytes(b'documentation\r\n');self.begin()
  self.assertEqual((self.target/'README.md').read_text(encoding='utf-8'),self.files['sample/README.md'],'fixture must decode to the same text')
  rc,out=self.run_install();self.assertNotEqual(rc,0);self.assertIn('existing copy differs',out);self.assertNotIn('already installed',out);self.assertEqual(self.snapshot(),self.before)
 def test_extra_file_is_not_identical(self):
  self.install_good_copy();(self.target/'NOTES.txt').write_text('user note');self.begin()
  rc,out=self.run_install();self.assertNotEqual(rc,0);self.assertIn('extra, missing or changed files',out);self.assertEqual(self.snapshot(),self.before)
 def test_missing_file_is_not_identical(self):
  self.install_good_copy();(self.target/'README.md').unlink();self.begin()
  rc,out=self.run_install();self.assertNotEqual(rc,0);self.assertIn('extra, missing or changed files',out);self.assertEqual(self.snapshot(),self.before)
 # --- the identity primitive, tested directly (not shadowed by the inventory check) ---
 def test_declared_bytes_match_direct(self):
  d=Path(self.tmp.name)/'bytes';d.mkdir()
  expected={'a.txt':b'one\n','b.txt':b'two\n'}
  (d/'a.txt').write_bytes(b'one\n');(d/'b.txt').write_bytes(b'two\n')
  self.assertTrue(installer._declared_bytes_match(d,expected))
  (d/'a.txt').write_bytes(b'one\r\n')        # same text, different bytes
  self.assertFalse(installer._declared_bytes_match(d,expected))
  (d/'a.txt').write_bytes(b'one\n');(d/'b.txt').unlink()   # a declared file absent
  self.assertFalse(installer._declared_bytes_match(d,expected))
 # --- what a dry run may claim ----------------------------------------------
 def test_dry_run_reports_destination_and_runs_no_verifier(self):
  self.begin()
  rc,out=self.run_install(dry=True);self.assertEqual(rc,0,out);self.assertIn('destination currently: absent',out);self.assertIn('verifier not run',out)
  self.assertEqual(self.snapshot(),self.before)
 def test_dry_run_reports_a_differing_destination(self):
  self.install_good_copy();(self.target/'SKILL.md').write_text('edited');self.begin()
  rc,out=self.run_install(dry=True);self.assertEqual(rc,0,out);self.assertIn('destination currently: different',out);self.assertEqual(self.snapshot(),self.before)
 def test_dry_run_cannot_bypass_a_bad_package(self):
  self.begin();del self.files['sample/skill.json']
  rc,out=self.run_install(dry=True);self.assertNotEqual(rc,0);self.assertEqual(self.snapshot(),self.before)
 # --- success and legacy compatibility ---------------------------------------
 def test_complete_install_writes_exact_package(self):
  self.begin();rc,out=self.run_install();self.assertEqual(rc,0,out)
  self.assertEqual(sorted(p.name for p in self.target.iterdir()),['README.md','SKILL.md','skill.json','test.py'])
  self.assertEqual((self.target/'SKILL.md').read_bytes(),self.skill.encode());self.assertIn('verified complete skill installed',out)
 def test_unmarked_manifestless_still_supported(self):
  self.begin();self.files['sample/SKILL.md']='---\nname: sample\n---\nTest.\n';del self.files['sample/skill.json']
  rc,out=self.run_install();self.assertEqual(rc,0,out);self.assertTrue((self.home/'skills/software-development/sample/SKILL.md').is_file())
 def test_legacy_verify_failure_still_says_installed(self):
  self.begin();self.files['sample/SKILL.md']='---\nname: sample\n---\nTest.\n'
  self.files['sample/skill.json']=json.dumps({k:v for k,v in self.manifest.items() if k!='sha256'});self.files['sample/test.py']='raise SystemExit(3)\n'
  rc,out=self.run_install();self.assertNotEqual(rc,0);self.assertIn('the skill is installed but not proven working',out)

if __name__=='__main__':unittest.main(verbosity=2)
