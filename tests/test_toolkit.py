import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import build
import package
import upstream

SKILLS = build.SKILLS
PLUGIN = build.PLUGIN


def upstream_fixture(root, entries):
    """Recreate the upstream invocation flag missing from projected Codex files."""
    files = {}
    for key, (path, mode) in entries.items():
        data = (root / path).read_bytes()
        if mode == '正文原文':
            data = data.replace(b'\n---\n', b'\ndisable-model-invocation: true\n---\n', 1)
        files[key] = data
    return files


class ToolkitTests(unittest.TestCase):
    def copy(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve() / 'library'
        for rel in build.distribution():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, root / rel)
        return root

    def test_selection_and_references(self):
        build.check()
        skills = ROOT / SKILLS
        self.assertEqual({p.parent.name for p in skills.rglob('SKILL.md')},
                         {'work-quality', 'reflect', 'correct', 'no-prose',
                          'sharpen', 'reframe', 'ketchup'})
        refdir = SKILLS / 'work-quality/references'
        refs = {p.relative_to(ROOT) for p in (ROOT / refdir).glob('principle-*.md')}
        self.assertEqual(len(refs), 7)
        flows = {refdir / 'figure-it-out.md', refdir / 'show-me-your-work.md'}
        self.assertEqual(build.links(ROOT, SKILLS / 'work-quality/SKILL.md'), refs | flows)
        self.assertIn(refdir / 'show-me-your-work.md', build.links(ROOT, refdir / 'figure-it-out.md'))
        helpers = {refdir / 'decision-log-template.tsv', SKILLS / 'work-quality/scripts/log.sh'}
        self.assertTrue(helpers <= build.links(ROOT, refdir / 'show-me-your-work.md'))
        lessons = refdir / 'principle-encode-lessons-in-structure.md'
        self.assertEqual(build.links(ROOT, SKILLS / 'correct/SKILL.md'),
                         {refdir / 'principle-fix-root-causes.md', lessons})
        self.assertEqual(build.links(ROOT, SKILLS / 'no-prose/SKILL.md'),
                         {lessons, SKILLS / 'no-prose/references/eval.md'})
        self.assertFalse(build.links(ROOT, SKILLS / 'reflect/SKILL.md') & refs)
        entries = upstream.verify()[1]
        self.assertEqual({p for p, mode in entries.values() if mode == '原文'}, refs | helpers)
        self.assertEqual({p for p, mode in entries.values() if mode == '正文原文'},
                         {SKILLS / name / 'SKILL.md' for name in ('sharpen', 'reframe')})
        for p in refs:
            text = (ROOT / p).read_text(encoding='utf-8')
            self.assertIn('name: ' + p.stem + '\n', text)
            self.assertIn('description:', text)

    def test_deferred_catalog_is_separate_from_selection(self):
        _, included = upstream.verify()
        doc = (ROOT / build.DEFERRED).read_text(encoding='utf-8')
        paths = re.findall(r'/blob/[0-9a-f]{40}/[^/]+/(skills/[^)]+\.md)\)', doc)
        self.assertEqual(len(paths), len(set(paths)))
        self.assertFalse(set(paths) & included.keys())
        skills = [p for p in paths if p.endswith('/SKILL.md')]
        self.assertEqual(len(skills), 44)
        self.assertEqual(len(skills) + sum(k.endswith('/SKILL.md') for k in included), 60)
        self.assertEqual(sum(p.startswith('skills/principle-') for p in skills), 17)
        self.assertEqual(len(paths) - len(skills), 21)
        self.assertIn(build.DEFERRED, build.distribution())

    def test_discovery_and_scope(self):
        for file in (ROOT / SKILLS).glob('*/SKILL.md'):
            text = file.read_text(encoding='utf-8')
            self.assertNotRegex(text, r'(?i)\.cursor/|poteto-agent|disable-model-invocation|【(按需|依赖|平台|通用)】')
            ui = (file.parent / 'agents/openai.yaml').read_text(encoding='utf-8')
            self.assertIn('allow_implicit_invocation: ' + str(file.parent.name == 'work-quality').lower(), ui)
            desc = json.loads(re.search(r'^  short_description: (.+)$', ui, re.M)[1])
            self.assertTrue(25 <= len(desc) <= 64)
        self.assertNotIn('agent-transcripts/', (ROOT / SKILLS / 'no-prose/references/eval.md').read_text())

    def test_only_runtime_manifests(self):
        files = build.distribution()
        self.assertEqual({f for f in files if f.suffix == '.json'}, {build.MANIFEST, build.MARKET})
        self.assertEqual({p for p in files if p.suffix in ('.csv', '.tsv', '.html', '.zip')},
                         {SKILLS / 'work-quality/references/decision-log-template.tsv'})
        for p in files:
            if p.suffix in ('.json', '.yaml'):
                self.assertNotRegex((ROOT / p).read_text(), r'github\.com/|pstack|upstream|依赖级别')

    def test_original_edit_and_extra_skill_are_detected(self):
        root = self.copy()
        f = next((root / SKILLS / 'work-quality/references').glob('principle-*.md'))
        old = f.read_bytes()
        f.write_bytes(old + b'\n')
        with self.assertRaisesRegex(ValueError, '原文已变化'):
            build.check(root)
        f.write_bytes(old)
        (root / SKILLS / 'work-quality/references/SKILL.md').write_bytes(old)
        with self.assertRaisesRegex(ValueError, '清单不符'):
            build.check(root)

    def test_body_sync_only_changes_invocation_metadata(self):
        _, entries = upstream.verify()
        old = upstream_fixture(ROOT, entries)
        for name in ('sharpen', 'reframe'):
            key = 'skills/' + name + '/SKILL.md'
            original = old[key] + b'\n---\ndisable-model-invocation: true\n'
            projected = upstream.synced(entries, {**old, key: original})[key]
            self.assertEqual(projected, original.replace(b'disable-model-invocation: true\n', b'', 1))
            changed = original.replace(b'disable-model-invocation: true', b'disable-model-invocation: false', 1)
            with self.assertRaisesRegex(ValueError, '调用设置变化'):
                upstream.synced(entries, {**old, key: changed})

    def test_helper_mapping_is_restricted(self):
        root = self.copy()
        doc = root / build.RECORD
        doc.write_text(doc.read_text().replace('scripts/log.sh', 'scripts/other.sh'))
        with self.assertRaisesRegex(ValueError, '清单路径异常'):
            upstream.read(root)

    @unittest.skipUnless(shutil.which('bash'), 'Bash is optional')
    def test_decision_log_preserves_rows_and_neutralizes_formulas(self):
        root = self.copy()
        script = root / SKILLS / 'work-quality/scripts/log.sh'
        header = (root / SKILLS / 'work-quality/references/decision-log-template.tsv').read_bytes()
        log = root.parent / 'sample/log.tsv'
        cmd = ['bash', str(script), str(log), 'check', '=test', '+a\nb', '-e\t1', '@result']
        subprocess.run(cmd, check=True)
        first = log.read_bytes()
        self.assertTrue(first.startswith(header))
        subprocess.run(cmd, check=True)
        self.assertTrue(log.read_bytes().startswith(first))
        lines = log.read_text().splitlines()
        self.assertEqual(len(lines), 3)
        for row in lines[1:]:
            ts, *values = row.split('\t')
            self.assertTrue(ts.endswith('Z'))
            self.assertEqual(values, ['check', "'=test", "'+a b", "'-e 1", "'@result"])

    def test_missing_reference_and_implicit_change(self):
        root = self.copy()
        f = root / SKILLS / 'no-prose/SKILL.md'
        old = f.read_text()
        f.write_text(old.replace('references/eval.md', 'references/missing.md'))
        with self.assertRaisesRegex(ValueError, '失效引用'):
            build.check(root)
        f.write_text(old)
        f = root / SKILLS / 'reflect/agents/openai.yaml'
        f.write_text(f.read_text().replace('false', 'true'))
        with self.assertRaisesRegex(ValueError, '调用设置'):
            build.check(root)

    def test_stage_uses_markdown_and_preserves_local_adaptations(self):
        root = self.copy()
        info, entries = upstream.verify(root)
        old = upstream_fixture(root, entries)
        new = dict(old)
        raw = next(k for k, (_, mode) in entries.items() if mode == '原文')
        edited = next(k for k, (_, mode) in entries.items() if mode == '适配')
        body = 'skills/sharpen/SKILL.md'
        for k in [raw, edited, body]:
            new[k] += b'\nCandidate note.\n'
        local = entries[edited][0]
        (root / local).write_bytes(old[edited] + b'\nLocal customization.\n')
        dest = root.parent / 'candidate'
        args = (root, dest, info, entries, 'a' * 40, '1.2.3', old, new)
        upstream.stage(*args)
        updated, _ = upstream.verify(dest)
        self.assertEqual(updated['上游版本'], '1.2.3')
        self.assertEqual(updated['选用校验'], upstream.digest(new))
        self.assertEqual((root / entries[raw][0]).read_bytes(), old[raw])
        self.assertEqual((dest / entries[raw][0]).read_bytes(), new[raw])
        self.assertEqual((dest / entries[body][0]).read_bytes(),
                         (root / entries[body][0]).read_bytes() + b'\nCandidate note.\n')
        self.assertEqual((dest / local).read_bytes(), (root / local).read_bytes())
        self.assertIn('+Candidate note.', (dest / 'REVIEW.md').read_text())
        with self.assertRaisesRegex(ValueError, 'REVIEW'):
            build.distribution(dest)
        with self.assertRaisesRegex(ValueError, '候选目录'):
            upstream.stage(*args)
        (dest / 'REVIEW.md').rename(root.parent / 'reviewed.md')
        build.check(dest)

    def test_unchanged_stage_is_ready_for_checks(self):
        root = self.copy()
        info, entries = upstream.verify(root)
        old = upstream_fixture(root, entries)
        dest = root.parent / 'same'
        upstream.stage(root, dest, info, entries, 'b' * 40, '1.2.4', old, old)
        self.assertFalse((dest / 'REVIEW.md').exists())
        self.assertEqual(build.distribution(dest), build.distribution(root))

    def test_invalid_mapping_rejected(self):
        root = self.copy()
        doc = root / build.RECORD
        doc.write_text(doc.read_text().replace('(skills/reflect/', '(skills/../reflect/'))
        with self.assertRaisesRegex(ValueError, '清单路径异常'):
            upstream.verify(root)

    def test_package_is_reproducible(self):
        root = self.copy()
        first, second = root.parent / 'first.zip', root.parent / 'second.zip'
        package.package(first, root)
        package.package(second, root)
        self.assertEqual(first.read_bytes(), second.read_bytes())
        with zipfile.ZipFile(first) as z:
            self.assertEqual(set(z.namelist()), {PLUGIN.name + '/' + p.as_posix() for p in build.distribution(root)})
            info = z.getinfo(PLUGIN.name + '/' + (SKILLS / 'work-quality/scripts/log.sh').as_posix())
            self.assertEqual((info.external_attr >> 16) & 0o777, 0o755)
        with self.assertRaises(FileExistsError):
            package.package(first, root)


if __name__ == '__main__':
    unittest.main()
