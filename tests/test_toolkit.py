import csv
from collections import Counter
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
        cls.catalog = doctor.read_table(doctor.CATALOG)
        with (ROOT / 'docs/tools.csv').open(encoding='utf-8-sig', newline='') as f:
            cls.sheet = {r['标识']: r for r in csv.DictReader(f)}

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
                entry = self.sheet[r['key']]
                self.assertTrue(entry['本版条件'] and r['purpose'] and entry['具体改动'])
                self.assertIn(entry['依赖级别'], build.LEVELS)
                self.assertTrue({'level', 'needs', 'upstream', 'probes', 'mode', 'change'}.isdisjoint(r))
                self.assertIn(r['path'], self.source)
                self.assertTrue(r['url'].endswith(self.lock['commit'] + '/pstack/' + r['path']))
                text = (PLUGIN / r['path']).read_text(encoding='utf-8')
                self.assertNotRegex(text, r'【(?:通用|按需|依赖|平台)】|\*\*(?:通用|按需|依赖|平台) · ')
                if r['kind'] == '流程':
                    self.assertEqual(entry['改动范围'], '流程改写')
                    continue
                front = text.split('---\n', 2)[1].splitlines()
                self.assertEqual(front[0], 'name: ' + r['key'])
                desc = json.loads(front[1].split(': ', 1)[1])
                self.assertTrue(0 < len(desc) < 1025)
                self.assertEqual(desc, r['purpose'])
                self.assertRegex(r['key'], r'^[a-z0-9]+(-[a-z0-9]+)*$')
                ui = (SKILLS / r['key'] / 'agents/openai.yaml').read_text(encoding='utf-8')
                self.assertIn('$' + build.NAME + ':' + r['key'], ui)
                self.assertIn('allow_implicit_invocation: ' + str(r['implicit']).lower(), ui)
                self.assertNotRegex(ui, r'【(?:通用|按需|依赖|平台)】| · (?:通用|按需|依赖|平台)')
                self.assertIn('display_name: ' + json.dumps(r['title'], ensure_ascii=False), ui)
                before = self.source[r['path']][0].split(b'---\n', 2)
                after = (PLUGIN / r['path']).read_bytes().split(b'---\n', 2)
                self.assertNotEqual(before[1], after[1])
                if entry['改动范围'] == '仅改入口':
                    self.assertEqual(after[2], before[2])
                elif entry['改动范围'] == '补充提示':
                    self.assertGreater(len(after[2]), len(before[2]))
                    self.assertTrue(after[2].endswith(before[2]))
                else:
                    self.assertEqual(entry['改动范围'], '正文改写')
                    self.assertFalse(after[2].endswith(before[2]))
                    self.assertTrue((ROOT / 'src/adapters' / (r['key'] + '.md')).is_file())

    def test_dependency_changes_only_affect_csv(self):
        source = build.read_catalog(self.source)
        old = build.render(self.lock, self.source, source)
        revised = build.read_catalog(self.source)
        for row in revised:
            row.update(level='平台' if row['level'] != '平台' else '通用',
                       needs='测试条件', upstream='测试工具', probes='test-command')
        new = build.render(self.lock, self.source, revised)
        self.assertEqual({k for k in old.keys() | new.keys() if old.get(k) != new.get(k)},
                         {'docs/tools.csv', build.PREFIX + 'TOOLS.csv'})
        self.assertEqual((PLUGIN / 'TOOLS.csv').read_bytes(), (ROOT / 'docs/tools.csv').read_bytes())
        self.assertEqual(Counter(r['改动范围'] for r in self.sheet.values()),
                         {'正文改写': 21, '补充提示': 11, '仅改入口': 28, '流程改写': 22})

    def test_principles_and_routing(self):
        mode = (SKILLS / 'poteto-mode/SKILL.md').read_text(encoding='utf-8')
        principles = [r for r in self.rows if r['key'].startswith('principle-')]
        self.assertEqual(len(principles), 24)
        for r in principles:
            self.assertIn(self.sheet[r['key']]['改动范围'], ('补充提示', '仅改入口'))
            self.assertIn('../' + r['key'] + '/SKILL.md', mode)
        for r in self.rows:
            if r['kind'] == '流程':
                self.assertIn('playbooks/' + r['key'] + '.md', mode)
        self.assertFalse((SKILLS / 'eval').exists())
        self.assertEqual(self.index['eval']['kind'], '流程')
        self.assertEqual({r['key'] for r in self.rows if r.get('implicit')}, {'setup-pstack'})
        self.assertEqual(self.sheet['make-bot-ui']['依赖级别'], '平台')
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
            self.assertIn('../' + build.PREFIX + r['path'], html)
            self.assertIn('data-mode="' + self.sheet[r['key']]['改动范围'] + '"', html)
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
            results = list(doctor.lookup(self.catalog, '$ai-workflow-toolkit:statechart', None))
            self.assertEqual(len(results), 1)
            self.assertIn('node', results[0]['path'])
            self.assertFalse(any(results[0]['path'].values()))
            self.assertEqual(list(doctor.lookup(self.catalog, 'statechart', '平台')), [])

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
