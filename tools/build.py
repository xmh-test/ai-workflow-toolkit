#!/usr/bin/env python3
"""Check the editable plugin in place. No code generation or network access."""
import argparse
import json
from pathlib import Path
import re
from upstream import ROOT, PLUGIN, RECORD, LOG_FILES, verify, require

MARKET = Path('.agents/plugins/marketplace.json')
MANIFEST = PLUGIN / '.codex-plugin/plugin.json'
SKILLS = PLUGIN / 'skills'
DEFERRED = PLUGIN / 'DEFERRED.md'


def links(root, file):
    targets = set()
    doc = (root / file).read_text(encoding='utf-8')
    for url in re.findall(r'\[[^\]]*\]\(([^)]+)\)', doc):
        if url.startswith(('https://', '#')):
            continue
        path = (root / file.parent / url.split('#', 1)[0]).resolve()
        require(root in path.parents and path.is_file(), f'失效引用 {file} → {url}')
        targets.add(path.relative_to(root))
    return targets


def check(root=ROOT):
    require(not (root / 'REVIEW.md').exists(), '请先复核候选目录的 REVIEW.md')
    _, entries = verify(root)
    manifest = json.loads((root / MANIFEST).read_bytes())
    market = json.loads((root / MARKET).read_bytes())
    entry, = market['plugins']
    require(entry['name'] == manifest['name'] == PLUGIN.name and
            Path(entry['source']['path']) == PLUGIN and manifest['skills'] == './skills/'
            and re.fullmatch(r'\d+\.\d+\.\d+', manifest['version']), '插件清单不一致')
    paths = {path for path, _ in entries.values()}
    skills = {f for f in paths if f.name == 'SKILL.md'}
    refs = paths - skills - LOG_FILES
    require(len(skills) == 7 and len(refs) == 10 and LOG_FILES <= paths,
            '预期七个入口、十份资料和两份审计工具文件')
    names = {f.parent.name for f in skills}
    shipped = paths | {RECORD, DEFERRED, MANIFEST, PLUGIN / 'LICENSE'}
    for f in skills:
        name = f.parent.name
        require(f.parent.parent == SKILLS, '技能目录层级错误')
        doc = (root / f).read_text(encoding='utf-8')
        header = re.match(r'^---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n', doc)
        require(header and header[1] == name and header[2].strip(), '入口有误 ' + str(f))
        settings = f.parent / 'agents/openai.yaml'
        shipped.add(settings)
        ui = (root / settings).read_text(encoding='utf-8')
        policy = re.findall(r'^  allow_implicit_invocation: (true|false)$', ui, re.M)
        require(policy == [str(name == 'work-quality').lower()] and
                f'${manifest["name"]}:{name}' in ui, '调用设置错误 ' + name)
    actual = set()
    for f in (root / PLUGIN).rglob('*'):
        require(not f.is_symlink(), '安装目录不接受符号链接 ' + str(f))
        if f.is_file() and f.name != '.DS_Store':
            actual.add(f.relative_to(root))
    require(actual == shipped, '插件文件与清单不符 ' + str(actual ^ shipped))
    reachable = set()
    for f in skills:
        reachable.update(links(root, f))
    require(refs <= reachable, '存在入口未引用的资料 ' + str(refs - reachable))
    for f in refs:
        reachable.update(links(root, f))
    require(LOG_FILES <= reachable, '审计流程缺少工具引用')
    for f in (RECORD, DEFERRED, Path('README.md')):
        links(root, f)
    for prompt in manifest['interface']['defaultPrompt']:
        require(any(f'${manifest["name"]}:{name} ' in prompt for name in names), '示例指向未知技能')
    return shipped


def distribution(root=ROOT):
    files = check(root) | {MARKET, Path('README.md'), Path('LICENSE'),
                           Path('.gitignore'), Path('.gitattributes')}
    for d in ('tools', 'tests'):
        files.update(f.relative_to(root) for f in (root / d).glob('*.py'))
    for f in files:
        require((root / f).is_file() and (root / f).resolve() == root / f, '无效路径 ' + str(f))
    return sorted(files)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='只读校验')
    parser.parse_args()
    try:
        distribution()
        print('插件校验通过，7 个入口，7 条原则，3 个按需流程。')
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(str(exc))
