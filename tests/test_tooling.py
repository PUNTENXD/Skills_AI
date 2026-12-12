"""Offline structural regressions; not a model quality or security certification."""
import contextlib
import io
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import zipfile
import hashlib
import json
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from validate import ROOT, validate_skill, validate_docx, main as validate
from package import pack, main as package


class TestTooling(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'repo'
        self.root.mkdir()
        for name in ('skills','templates'):
            shutil.copytree(ROOT / name, self.root / name)
        self.folder = self.root / 'skills/agentic-architect'
        self.skill = self.folder / 'SKILL.md'

    def status(self, fn=validate):
        with contextlib.redirect_stdout(io.StringIO()):
            return fn(self.root)

    def change(self, a, b):
        self.skill.write_text(self.skill.read_text().replace(a,b), encoding='utf-8')

    def rejects(self):
        with self.assertRaises((ValueError, OSError, UnicodeError)):
            validate_skill(self.folder)

    def test_current(self): self.assertEqual(self.status(), 0)
    def test_future_version(self):
        current = validate_skill(self.folder)[0]
        future = str(int(current.split('.')[0]) + 1) + '.0.0'
        self.change(f'version: "{current}"', f'version: "{future}"')
        self.assertEqual(validate_skill(self.folder)[0], future)
    def test_new_skill(self):
        new = self.folder.parent / 'new-skill'
        shutil.copytree(self.folder,new)
        p = new / 'SKILL.md'; p.write_text(p.read_text().replace('name: agentic-architect','name: new-skill'))
        self.assertEqual(self.status(),0)
    def test_missing_required(self):
        shutil.rmtree(self.folder); self.assertEqual(self.status(),1)
    def test_name_mismatch(self):
        self.change('name: agentic-architect','name: wrong'); self.rejects()
    def test_bad_name(self):
        self.change('name: agentic-architect','name: agentic--architect'); self.rejects()
    def test_duplicate_metadata(self):
        self.change('metadata:','name: agentic-architect\nmetadata:'); self.rejects()
    def test_missing_ref(self):
        (self.folder/'references/architecture-checklist.md').unlink(); self.rejects()
    def test_traversal(self):
        self.change('references/architecture-checklist.md','references/../../README.md'); self.rejects()
    def test_private_key_file(self):
        (self.folder/'references/private.pem').write_text('DUMMY'); self.rejects()
    def test_secret_marker(self):
        (self.folder/'references/leak.md').write_text('-----BEGIN ' + 'PRIVATE KEY-----'); self.rejects()
    def test_hidden(self):
        (self.folder/'references/.env').write_text('DUMMY=1'); self.rejects()
    def test_symlink(self):
        (self.folder/'references/link.md').symlink_to(self.skill); self.rejects()
    def test_symlink_directory(self):
        (self.folder/'assets').symlink_to(self.folder/'references',target_is_directory=True); self.rejects()
    def test_nested_skill(self):
        (self.folder/'references/SKILL.md').write_text('nested'); self.rejects()
    def test_binary(self):
        (self.folder/'references/binary.txt').write_bytes(b'\xff\x00'); self.rejects()
    def test_too_large(self):
        (self.folder/'references/big.txt').write_bytes(b'x'*(1024*1024+1)); self.rejects()
    def test_bad_docx(self):
        (self.root/'templates/makalah.docx').write_bytes(b'bad'); self.assertEqual(self.status(),1)
    def test_docx_external(self):
        p=self.root/'templates/makalah.docx'
        with zipfile.ZipFile(p,'a') as z: z.writestr('test.rels','<Relationships><Relationship TargetMode="External"/></Relationships>')
        with self.assertRaises(ValueError): validate_docx(p)
    def test_reproducible(self):
        a=self.root/'a.zip'; b=self.root/'b.zip'; pack(self.folder,a)
        self.skill.touch(); pack(self.folder,b); self.assertEqual(a.read_bytes(),b.read_bytes())
    def test_archive_root(self):
        a=self.root/'a.zip'; pack(self.folder,a)
        with zipfile.ZipFile(a) as z:
            self.assertEqual(z.namelist().count('SKILL.md'),1); self.assertIsNone(z.testzip())
            self.assertTrue(all(not n.startswith('/') and '..' not in n.split('/') for n in z.namelist()))
    def test_manifest(self):
        self.assertEqual(self.status(package),0)
        records=json.loads((self.root/'dist/manifest.json').read_text())
        self.assertEqual(len(records),len(list((self.root/'skills').iterdir())))
        for row in records: self.assertEqual(hashlib.sha256((self.root/'dist'/row['file']).read_bytes()).hexdigest(),row['sha256'])
    def test_stale_archive(self):
        dist=self.root/'dist'; dist.mkdir(); (dist/'retired.zip').write_bytes(b'old')
        self.assertEqual(self.status(package),1)
        self.assertEqual((dist/'retired.zip').read_bytes(),b'old')
        self.assertFalse((dist/'manifest.json').exists())
    def test_invalid_no_dist(self):
        self.change('name: agentic-architect','name: wrong'); self.assertEqual(self.status(package),1); self.assertFalse((self.root/'dist').exists())
    def test_skills_root_symlink(self):
        p=self.root/'skills'; p.rename(self.root/'real'); p.symlink_to(self.root/'real',target_is_directory=True); self.assertEqual(self.status(),1)

if __name__ == '__main__': unittest.main()
