#!/usr/bin/env python3
"""Offline, deterministic renderer. The editable inputs live under src/."""
import argparse
import csv
import io
import os
import json
import re
from upstream import ROOT, PLAY, SKILL, digest, names, read, require, check_name
from catalog import render_md, render_html, read_table

NAME = 'ai-workflow-toolkit'
PREFIX = 'plugins/' + NAME + '/'
SRC = ROOT / 'src'
LEDGER = ROOT / 'generated.json'
REVIEW = SRC / 'reviewed.json'
LEVELS = ('通用', '按需', '依赖', '平台')
NOTES = {
    'statechart': '先核验工具版本。上游脚本在部分路径会联网安装组件，使用前确认允许下载及执行，缺少许可时仅列准备步骤。只在隔离副本运行可信输入。图像转换可选。',
    'technical-writing': '遵循目标语言和用户项目的写作、路径脱敏及格式规范。相关写作建议见 [unslop](../unslop/SKILL.md)。',
    'typescript-best-practices': '先阅读[类型约束](../principle-type-system-discipline/SKILL.md)。',
    'unslop': '在目标语言中应用相应写作原则，保留原意和事实。',
    'principle-never-block-on-the-human': '只适用于当前任务已获授权的可逆步骤。宿主权限、项目限制、用户指定范围和停止指令始终有效。',
    'principle-guard-the-context-window': '长任务先分段、限定范围并总结阶段证据，只有宿主支持并已获授权时才委派。',
    'principle-migrate-callers-then-delete-legacy-apis': '仅在获得变更授权并确认旧接口不再承担外部兼容义务时执行移除。',
    'create-formal-verification-skill': '在用户指定的项目源码内编写验证技能。验证工具、输入和资源消耗应与授权范围相符。',
    'ketchup-video': '使用已获准的输出位置和素材，缺少渲染或检查工具时改交文字结果，不声称生成视频。',
}


def dump(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + '\n'


def read_catalog(files):
    rows = read_table(SRC / 'catalog.csv')
    expected = set(names(files, SKILL)) | set(names(files, PLAY))
    got = {r['key'] for r in rows}
    require(got == expected and len(rows) == len(expected),
            '技能或流程增删，需维护 src/catalog.csv ' + str(sorted(got ^ expected)))
    for r in rows:
        key = r['key']
        play = r['group'] == '流程'
        path = ('skills/poteto-mode/playbooks/' + key + '.md' if play
                else 'skills/' + key + '/SKILL.md')
        require(path in files and r['level'] in LEVELS and None not in r and
                all(r[k] for k in ('purpose', 'needs', 'title', 'group')) and r['probes'] is not None,
                '清单字段不完整 ' + key)
        r['path'] = path
        r['kind'] = '流程' if play else '技能'
        r['adapted'] = play or (SRC / 'adapters' / (key + '.md')).is_file()
    for directory, kind in [('playbooks', '流程'), ('adapters', '技能')]:
        actual = {x.stem for x in (SRC / directory).glob('*.md')}
        expected = {r['key'] for r in rows if r['kind'] == kind and r['adapted']}
        require(actual == expected, '检查本地适配文件 ' + str(sorted(actual ^ expected)))
    return rows


def ship(path):
    # Never import Cursor agents, automations, watcher/bootstrap code or fixture trees.
    return path.startswith((
        'skills/show-me-your-work/references/', 'skills/create-verification-skill/references/',
        'skills/statechart/references/', 'skills/typescript-best-practices/references/'
    )) or path == 'skills/show-me-your-work/scripts/log.sh' or (
        path.startswith('skills/statechart/scripts/') and '/scripts/test/' not in path)


def review_map(rows, files):
    checks = {r['key']: digest(files[r['path']][0]) for r in rows}
    assets = [[p, digest(data), mode] for p, (data, mode) in sorted(files.items()) if ship(p)]
    checks['bundled-assets'] = digest(dump(assets).encode())
    return checks


def verify_review(rows, files, accept):
    wanted = review_map(rows, files)
    recorded = json.loads(REVIEW.read_text(encoding='utf-8')) if REVIEW.exists() else {}
    changed = {key for key in recorded.keys() | wanted.keys() if recorded.get(key) != wanted.get(key)}
    if accept:
        require(set(accept) == changed, '请逐项复核下列全部变化再确认 ' + ' '.join(sorted(changed)))
        REVIEW.write_text(dump(wanted), encoding='utf-8')
    else:
        require(not changed, '上游内容有变化，复核后用 --accept 明确列出 ' + ' '.join(sorted(changed)))


def render_index(rows, kind):
    is_flow = kind == 'playbooks'
    selected = (r for r in rows if (r['kind'] == '流程' if is_flow else r['key'].startswith('principle-')))
    lines = []
    for r in selected:
        target = 'playbooks/' + r['key'] + '.md' if is_flow else '../' + r['key'] + '/SKILL.md'
        lines.append(f"- [{r['title']}]({target}) · {r['purpose']}")
    return '\n'.join(lines)


def render_row(r, src, rows):
    key = r['key']
    play = r['kind'] == '流程'
    if r['adapted']:
        directory = 'playbooks' if play else 'adapters'
        body = (SRC / directory / (key + '.md')).read_text(encoding='utf-8')
        if key == 'poteto-mode':
            for name in ('principles', 'playbooks'):
                body = body.replace('{{' + name + '}}', render_index(rows, name))
        body = body.replace('{{source}}', r['url'])
    if play:
        r['mode'] = '流程改写'
        return f"# {r['title']}\n\n" + body.strip() + '\n', None
    require(re.search(r'^name:\s*' + re.escape(key) + r'\s*$', src, re.M), '上游名称变化 ' + key)
    original = src.split('---\n', 2)[2]
    front = '---\nname: ' + key + '\ndescription: ' + json.dumps(r['purpose'], ensure_ascii=False) + '\n---\n'
    header = ''
    if key in {'ketchup', 'ketchup-video', 'create-formal-verification-skill', 'maintain-formal-verification-skill'}:
        header += '原文中的斜杠技能名请按同插件相对路径读取，或在 Codex 用 `$ai-workflow-toolkit:技能名` 指定。可视化工具按可用性选用。\n\n'
    if key in NOTES:
        header += NOTES[key] + '\n\n'
    if r['adapted']:
        body = '\n' + header + body.strip() + '\n'
    elif header:
        body = '\n' + header.rstrip() + '\n' + original
    else:
        body = original
    r['mode'] = ('仅改入口' if body == original else
                 '补充提示' if body.endswith(original) else '正文改写')
    implicit = not bool(re.search(r'^disable-model-invocation:\s*true\s*$', src, re.M))
    short = r['purpose']
    if len(short) < 25:
        short += '。查看适用场景和验证方法'
    title = r['title']
    # JSON strings are valid quoted YAML scalars.
    ui = 'interface:\n' + ''.join(
        f'  {k}: {json.dumps(v, ensure_ascii=False)}\n' for k, v in (
            ('display_name', title), ('short_description', short),
            ('default_prompt', '使用 $' + NAME + ':' + key + ' ' + r['purpose'] + '。')))
    ui += 'policy:\n  allow_implicit_invocation: ' + str(implicit).lower() + '\n'
    r['implicit'] = implicit
    return front + body, ui


def render(lock, files, rows):
    out = {}
    def add(path, text, mode=0o644):
        check_name(path)
        require(path not in out, '重复输出 ' + path)
        out[path] = (text.encode() if isinstance(text, str) else text, mode)
    manifest = json.loads((SRC / 'manifest.json').read_text(encoding='utf-8'))
    require(manifest['name'] == NAME and manifest['skills'] == './skills/', '插件名称或目录已变化')
    add(PREFIX + '.codex-plugin/plugin.json', dump(manifest))
    add('LICENSE', files['LICENSE'][0])
    add(PREFIX + 'LICENSE', files['LICENSE'][0])
    add(PREFIX + 'UPSTREAM.json', dump(lock))
    base = lock['repository'] + '/blob/' + lock['commit'] + '/pstack/'
    for r in rows:
        path = r['path']
        r['url'] = base + path
        body, ui = render_row(r, files[path][0].decode(), rows)
        if r['mode'] == '仅改入口':
            r['change'] = '保留上游正文，仅调整中文说明和 Codex 调用配置。'
        require(r['change'], '请在 src/catalog.csv 补充具体改动 ' + r['key'])
        add(PREFIX + path, body)
        if ui is not None:
            add(PREFIX + 'skills/' + r['key'] + '/agents/openai.yaml', ui)
    for path, (data, mode) in sorted(files.items()):
        if ship(path):
            add(PREFIX + path, data, mode)
    fields = ('kind', 'group', 'title', 'key', 'purpose', 'path', 'url', 'implicit')
    index = [{k: r[k] for k in fields if k in r} for r in rows]
    add(PREFIX + 'TOOLS.md', render_md(index, lock))
    add(PREFIX + 'catalog.json', dump(index))
    add('docs/tools.html', render_html(rows, lock))
    sheet = '\ufeff' + make_csv(rows)
    add('docs/tools.csv', sheet)
    add(PREFIX + 'TOOLS.csv', sheet)
    return out


def make_csv(rows):
    buf = io.StringIO(newline='')
    writer = csv.writer(buf)
    writer.writerow(['类型', '分组', '名称', '标识', '改动范围', '具体改动', '依赖级别', '本版条件',
                     '上游工具与差异', '候选命令', '用途', '原文固定链接'])
    for r in rows:
        writer.writerow([r[k] for k in ('kind','group','title','key','mode','change','level',
                                        'needs','upstream','probes','purpose','url')])
    return buf.getvalue()


def hashes(outputs):
    return {path: [digest(data), mode] for path, (data, mode) in sorted(outputs.items())}


def publish(outputs, check):
    wanted = hashes(outputs)
    old = json.loads(LEDGER.read_text(encoding='utf-8')) if LEDGER.exists() else {}
    extra = []
    for path in (ROOT / PREFIX).rglob('*'):
        rel = path.relative_to(ROOT).as_posix()
        if path.is_symlink() or (path.is_file() and rel not in wanted and path.name != '.DS_Store'):
            extra.append(rel)
    require(not extra, '输出含未登记文件，先备份并移出 ' + str(extra[:4]))
    for rel in wanted:
        path = ROOT / rel
        require(not path.is_symlink() and ROOT in path.resolve().parents, '输出路径越界 ' + rel)
        if path.exists():
            current = digest(path.read_bytes())
            require(current in (wanted[rel][0], old.get(rel, [None])[0]),
                    '已手动修改生成文件，请先把改动迁移到 src/ ' + rel)
            if check:
                require(current == wanted[rel][0], '需重新生成 ' + rel)
                if wanted[rel][1] == 0o755 and os.name != 'nt':
                    require(path.stat().st_mode & 0o111, '缺少执行位 ' + rel)
        elif check:
            raise ValueError('缺少生成文件 ' + rel)
    if check:
        require(wanted == old, '生成记录需要更新')
        return
    for rel, (data, mode) in outputs.items():
        path = ROOT / rel
        path.parent.mkdir(exist_ok=True, parents=True)
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)
        path.chmod(mode)
    LEDGER.write_text(dump(wanted), encoding='utf-8')


def build(check=False, accept=None):
    lock, files = read()
    rows = read_catalog(files)
    verify_review(rows, files, accept)
    outputs = render(lock, files, rows)
    publish(outputs, check)
    print('已核对' if check else '已构建', NAME, '· pstack', lock['version'],
          '·', lock['skills'], '个技能 ·', lock['playbooks'], '个流程')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument('--check', action='store_true', help='只读核对源文件和所有生成文件')
    flags.add_argument('--accept', nargs='+', help='确认已经人工复核的上游变更键名')
    args = parser.parse_args()
    try:
        build(args.check, args.accept)
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(str(exc))
