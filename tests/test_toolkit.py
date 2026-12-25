import csv
import io
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import build
import doctor
import upstream

PLUGIN = ROOT / build.PREFIX
SKILLS = PLUGIN / 'skills'


class ToolkitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lock, cls.source = upstream.read()
        cls.rows = json.loads((PLUGIN / 'catalog.json').read_bytes())
        cls.index = {r['key']: r for r in cls.rows}

    def test_manifest_and_marketplace(self):
        market = json.loads((ROOT / '.agents/plugins/marketplace.json').read_bytes())
        manifest = json.loads((PLUGIN / '.codex-plugin/plugin.json').read_bytes())
        entry, = market['plugins']
        self.assertEqual((ROOT / entry['source']['path']).resolve(), PLUGIN)
        self.assertEqual(entry['name'], manifest['name'])
        self.assertEqual(manifest['name'], build.NAME)
        self.assertEqual(PLUGIN / manifest['skills'], SKILLS)
        self.assertRegex(manifest['version'], r'^\d+\.\d+\.\d+$')
        self.assertEqual(self.lock, json.loads((PLUGIN / 'UPSTREAM.json').read_bytes()))
        for p in [ROOT / 'LICENSE', PLUGIN / 'LICENSE']:
            self.assertEqual(p.read_bytes(), self.source['LICENSE'][0])

    def test_all_entries_and_origins(self):
        self.assertEqual(len(self.rows), self.lock['skills'] + self.lock['playbooks'])
        self.assertEqual(len(list(SKILLS.glob('*/SKILL.md'))), self.lock['skills'])
        self.assertEqual(len(list((SKILLS / 'poteto-mode/playbooks').glob('*.md'))), self.lock['playbooks'])
        self.assertEqual(len(self.rows), len(self.index))
        for r in self.rows:
            with self.subTest(name=r['key']):
                self.assertTrue(r['needs'] and r['purpose'])
                self.assertIn(r['path'], self.source)
                self.assertTrue(r['url'].endswith(self.lock['commit'] + '/pstack/' + r['path']))
                text = (PLUGIN / r['path']).read_text(encoding='utf-8')
                self.assertIn('**' + r['level'] + ' · ', text)
                if r['kind'] == '流程':
                    continue
                front = text.split('---\n', 2)[1].splitlines()
                self.assertEqual(front[0], 'name: ' + r['key'])
                desc = json.loads(front[1].split(': ', 1)[1])
                self.assertTrue(0 < len(desc) < 1025)
                self.assertTrue(desc.startswith('【' + r['level'] + '】'))
                self.assertRegex(r['key'], r'^[a-z0-9]+(-[a-z0-9]+)*$')
                ui = (SKILLS / r['key'] / 'agents/openai.yaml').read_text(encoding='utf-8')
                self.assertIn('$' + build.NAME + ':' + r['key'], ui)
                self.assertIn('allow_implicit_invocation: ' + str(r['implicit']).lower(), ui)
                if r['mode'] == '原文':
                    original = self.source[r['path']][0].decode().split('---\n', 2)[2].strip()
                    self.assertIn(original, text)

    def test_principles_and_routing(self):
        mode = (SKILLS / 'poteto-mode/SKILL.md').read_text(encoding='utf-8')
        principles = [r for r in self.rows if r['key'].startswith('principle-')]
        self.assertEqual(len(principles), 24)
        for r in principles:
            self.assertEqual(r['mode'], '原文')
            self.assertIn('../' + r['key'] + '/SKILL.md', mode)
        for r in self.rows:
            if r['kind'] == '流程':
                self.assertIn('playbooks/' + r['key'] + '.md', mode)
        self.assertFalse((SKILLS / 'eval').exists())
        self.assertEqual(self.index['eval']['kind'], '流程')
        self.assertEqual({r['key'] for r in self.rows if r.get('implicit')}, {'setup-pstack'})
        self.assertEqual(self.index['make-bot-ui']['level'], '平台')
        self.assertFalse((PLUGIN / 'automations').exists())

    def test_links_and_catalogue(self):
        for f in [ROOT / 'README.md', ROOT / 'docs/SYNC.md', *PLUGIN.rglob('*.md')]:
            for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)', f.read_text(encoding='utf-8')):
                if '://' not in link:
                    self.assertTrue((f.parent / link.split('#')[0]).exists(), (f.name, link))
        html = (ROOT / 'docs/tools.html').read_text(encoding='utf-8')
        self.assertEqual(html.count('<tr data-group='), len(self.rows))
        for r in self.rows:
            self.assertIn(r['url'], html)
        with (ROOT / 'docs/tools.csv').open(encoding='utf-8-sig', newline='') as f:
            self.assertEqual([r['标识'] for r in csv.DictReader(f)], list(self.index))

    def test_no_unreviewed_source_or_extra_output(self):
        build.build(check=True)
        changed = dict(self.source)
        key = 'skills/reflect/SKILL.md'
        changed[key] = (changed[key][0] + b'\nchange\n', 0o644)
        with self.assertRaisesRegex(ValueError, 'reflect'):
            build.verify_review(build.read_catalog(changed), changed, None)
        changed['skills/new-example/SKILL.md'] = changed[key]
        with self.assertRaisesRegex(ValueError, 'new-example'):
            build.read_catalog(changed)

    def test_doctor_does_not_run_tools(self):
        with patch('shutil.which', return_value=None), patch('subprocess.Popen', side_effect=AssertionError):
            results = list(doctor.lookup(self.rows, '$ai-workflow-toolkit:statechart', None))
            self.assertEqual(len(results), 1)
            self.assertIn('node', results[0]['path'])
            self.assertFalse(any(results[0]['path'].values()))
            self.assertEqual(list(doctor.lookup(self.rows, 'statechart', '平台')), [])

    def test_reject_zip_traversal_and_symlink(self):
        for name, mode in [('../x', 0o100644), ('/x', 0o100644), ('safe/x', 0o120777)]:
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, 'w') as z:
                member = zipfile.ZipInfo(name)
                member.external_attr = mode << 16
                z.writestr(member, b'x')
            with self.assertRaises(ValueError):
                upstream.unpack(buf.getvalue())

    def test_stage_offline_and_preserve_manual_edits(self):
        raw = (ROOT / upstream.ARCHIVE).read_bytes()
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / 'candidate'
            upstream.stage(d, raw, self.lock, 'test', self.source, self.source)
            self.assertEqual(upstream.read(d)[0], self.lock)
            with self.assertRaises(ValueError):
                upstream.stage(d, raw, self.lock, 'test', self.source, self.source)
            cmd = [sys.executable, '-B', 'tools/build.py']
            subprocess.run(cmd, cwd=d, check=True, capture_output=True)
            generated = d / build.PREFIX / 'skills/reflect/SKILL.md'
            generated.write_bytes(b'local manual change')
            p = subprocess.run(cmd, cwd=d, capture_output=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertEqual(generated.read_bytes(), b'local manual change')
            (d / upstream.ARCHIVE).write_bytes(raw + b'damaged')
            with self.assertRaises(ValueError):
                upstream.read(d)

    def test_change_report(self):
        k = 'skills/sample/SKILL.md'
        old = {k: (b'old', 0o644), 'gone': (b'', 0o644)}
        new = {k: (b'new', 0o644), 'added': (b'', 0o644)}
        self.assertEqual(len(upstream.diff(old, new)), 3)
        result = list(upstream.textual_diff(old, new))
        self.assertIn('-old', result)
        self.assertIn('+new', result)

    @unittest.skipUnless(shutil.which('bash'), 'Bash 不可用')
    def test_log_script_against_synthetic_inputs(self):
        tool = SKILLS / 'show-me-your-work/scripts/log.sh'
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / 'sample.tsv'
            for i in range(2):
                subprocess.run(['bash', str(tool), str(log), 'choose', '=2+2', 'a\tb', 'one\ntwo', str(i)],
                               check=True, cwd=td)
            rows = list(csv.reader(log.read_text(encoding='utf-8').splitlines(), delimiter='\t'))
            self.assertEqual(len(rows), 3)
            self.assertTrue(all(len(row) == 6 for row in rows))
            self.assertEqual(rows[1][2:5], ["'=2+2", 'a b', 'one two'])


if __name__ == '__main__':
    unittest.main()
