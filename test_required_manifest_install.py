#!/usr/bin/env python3
"""Regression tests for opt-in complete-package installations; fake homes only."""
import contextlib, hashlib, importlib.util, io, json, os, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('installer',HERE/'install.py')
installer=importlib.util.module_from_spec(spec);spec.loader.exec_module(installer)
class ManifestInstall(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(prefix='required-manifest-',dir=os.getenv('TMPDIR'))
  self.home=Path(self.tmp.name)/'home'; self.home.mkdir()
  self.target=self.home/'skills'/'test-category'/'sample'; self.target.mkdir(parents=True)
  (self.target/'SKILL.md').write_text('PRIOR CONTENT',encoding='utf-8')
  self.skill='---\nname: sample\nrequires_manifest: true\n---\nTest.\n'
  self.manifest={'name':'sample','category':'test-category','skill_files':['README.md','skill.json','test.py'], 'verify_skill':'test.py'}
  self.files={'sample/SKILL.md':self.skill,'sample/README.md':'documentation','sample/test.py':'print("verify ran")\n'}
  self.seal_manifest()
 def seal_manifest(self):
  self.manifest['sha256']={name:hashlib.sha256(self.files['sample/'+name].encode()).hexdigest() for name in ('SKILL.md','README.md','test.py')}
  self.files['sample/skill.json']=json.dumps(self.manifest)
 def tearDown(self):self.tmp.cleanup()
 def install(self):
  with patch.dict(os.environ,{'HERMES_HOME':str(self.home)}),patch.object(installer,'fetch',side_effect=lambda name,quiet=False:self.files.get(name)),contextlib.redirect_stdout(io.StringIO()):
   return installer.install('sample',False,True)
 def assert_original(self):
  self.assertEqual((self.target/'SKILL.md').read_text(), 'PRIOR CONTENT')
  self.assertEqual(sorted(p.name for p in self.target.iterdir()),['SKILL.md'])
  self.assertFalse((self.home/'skills/software-development/sample').exists())
 def test_marked_missing_manifest_fails_without_write(self):
  del self.files['sample/skill.json'];self.assertNotEqual(self.install(),0);self.assert_original()
 def test_marked_missing_support_fails_without_write(self):
  (self.target/'SKILL.md').unlink();self.target.rmdir()
  del self.files['sample/README.md'];self.assertNotEqual(self.install(),0);self.assertFalse(self.target.exists())
 def test_marked_failing_verifier_fails_without_write(self):
  (self.target/'SKILL.md').unlink();self.target.rmdir()
  self.files['sample/test.py']='raise SystemExit(3)\n';self.seal_manifest();self.assertNotEqual(self.install(),0);self.assertFalse(self.target.exists())
 def test_hash_mismatch_fails_without_write(self):
  (self.target/'SKILL.md').unlink();self.target.rmdir()
  self.files['sample/README.md']='unexpected newer or stale bytes'
  self.assertNotEqual(self.install(),0);self.assertFalse(self.target.exists())
 def test_marked_complete_install(self):
  (self.target/'SKILL.md').unlink();self.target.rmdir()
  self.assertEqual(self.install(),0);self.assertEqual((self.target/'SKILL.md').read_text(),self.skill)
  self.assertEqual((self.target/'README.md').read_text(),'documentation')
  self.assertEqual((self.target/'test.py').read_text(),self.files['sample/test.py'])
 def test_existing_unknown_copy_is_preserved(self):
  self.assertNotEqual(self.install(),0);self.assert_original()
 def test_shadow_in_another_category_is_preserved(self):
  (self.target/'SKILL.md').unlink();self.target.rmdir()
  shadow=self.home/'skills'/'other-category'/'sample'/'SKILL.md';shadow.parent.mkdir(parents=True);shadow.write_text('SHADOW',encoding='utf-8')
  self.assertNotEqual(self.install(),0)
  self.assertEqual(shadow.read_text(),'SHADOW');self.assertFalse(self.target.exists())
 def test_no_verify_cannot_bypass_gate(self):
  (self.target/'SKILL.md').unlink();self.target.rmdir()
  with patch.dict(os.environ,{'HERMES_HOME':str(self.home)}),patch.object(installer,'fetch',side_effect=lambda name,quiet=False:self.files.get(name)),contextlib.redirect_stdout(io.StringIO()):
   self.assertNotEqual(installer.install('sample',False,False),0)
  self.assertFalse(self.target.exists())
 def test_unmarked_manifestless_compatibility(self):
  self.files['sample/SKILL.md']='---\nname: sample\n---\nTest.\n';del self.files['sample/skill.json']
  self.assertEqual(self.install(),0)
  self.assertTrue((self.home/'skills/software-development/sample/SKILL.md').is_file())
if __name__=='__main__':unittest.main(verbosity=2)
