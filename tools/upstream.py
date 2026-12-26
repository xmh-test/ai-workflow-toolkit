#!/usr/bin/env python3
"""Verify the Markdown selection, compare two Git revisions, or stage a review copy."""
import argparse
from contextlib import contextmanager
import difflib
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = Path("plugins/ai-workflow-toolkit")
RECORD = PLUGIN / "UPSTREAM.md"
LOG_FILES = {PLUGIN / 'skills/work-quality/scripts/log.sh',
             PLUGIN / 'skills/work-quality/references/decision-log-template.tsv'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(files):
    h = hashlib.sha256()
    for key, data in sorted(files.items()):
        h.update(key.encode() + b'\0' + hashlib.sha256(data).digest())
    return h.hexdigest()


def safe(path):
    p = PurePosixPath(path)
    return (bool(p.parts) and not p.is_absolute() and str(p) == path
            and '..' not in p.parts and not any(c in path for c in '\\:\0\r\n'))


def read(root=ROOT):
    doc = (root / RECORD).read_text(encoding='utf-8')
    fields = dict(re.findall(r'^- (\S+) `([^`\n]+)`$', doc, re.M))
    require(re.fullmatch(r'https://[A-Za-z0-9.-]+/[\w.-]+/[\w.-]+', fields['仓库'])
            and safe(fields['目录']) and re.fullmatch(r'[\w.][\w./-]*', fields['分支'])
            and re.fullmatch('[0-9a-f]{40}', fields['上游提交']), '请检查 Markdown 来源字段')
    table = re.findall(r'^\| \[[^\]]+\]\(([^)]+)\) \| `([^`]+)` \| (原文|正文原文|适配) \|', doc, re.M)
    entries = {}
    for target, path, mode in table:
        markdown = target.endswith('.md') and path.endswith('.md')
        helper = (PLUGIN / target in LOG_FILES and mode == '原文' and
                  PurePosixPath(path).parts[2:] == PurePosixPath(target).parts[2:])
        require(safe(target) and safe(path) and target.startswith('skills/') and
                path.startswith('skills/') and (markdown or helper), '清单路径异常 ' + target)
        require(path not in entries, '重复上游路径 ' + path)
        entries[path] = (PLUGIN / target, mode)
    require(entries and len(set(dest for dest, _ in entries.values())) == len(entries),
            '选用清单空白或重复')
    return fields, entries


def synced(entries, files):
    """Project upstream files into the exact bytes maintained automatically."""
    result = {}
    for key, (_, mode) in entries.items():
        if mode == '适配':
            continue
        data = files[key]
        if mode == '正文原文':
            header, sep, body = data.partition(b'\n---\n')
            lines = header.split(b'\n')
            flag = b'disable-model-invocation: true'
            require(sep and lines[0] == b'---' and lines.count(flag) == 1,
                    '上游调用设置变化，请复核 ' + key)
            lines.remove(flag)
            data = b'\n'.join(lines) + sep + body
        result[key] = data
    return result


def verify(root=ROOT):
    fields, entries = read(root)
    raw = {}
    for key, (dest, mode) in entries.items():
        f = root / dest
        require(f.is_file() and f.resolve() == f, '本地条目缺失或重定向 ' + str(dest))
        if mode != '适配':
            raw[key] = f.read_bytes()
    require(raw and digest(raw) == fields['原文校验'], '原文已变化，请先核对上游基准')
    require((root / 'LICENSE').read_bytes() == (root / PLUGIN / 'LICENSE').read_bytes(),
            '本地许可不一致')
    return fields, entries


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


@contextmanager
def repository(local, fields, ref):
    if local:
        yield local.resolve(), ref or 'HEAD'
        return
    with tempfile.TemporaryDirectory() as td:
        git(td, 'init', '-q')
        git(td, 'remote', 'add', 'origin', fields['仓库'] + '.git')
        git(td, 'config', 'remote.origin.promisor', 'true')
        git(td, 'config', 'remote.origin.partialclonefilter', 'blob:none')
        git(td, '-c', 'protocol.file.allow=never', 'fetch', '--depth=1', '--no-tags',
            '--filter=blob:none', '--quiet', 'origin', ref or 'refs/heads/' + fields['分支'])
        tip = git(td, 'rev-parse', 'FETCH_HEAD').decode().strip()
        if tip != fields['上游提交']:
            git(td, '-c', 'protocol.file.allow=never', 'fetch', '--depth=1', '--no-tags',
                '--filter=blob:none', '--quiet', 'origin', fields['上游提交'])
        yield Path(td), tip


def snapshot(repo, ref, fields, entries, root=ROOT):
    sha = git(repo, 'rev-parse', '--verify', ref + '^{commit}').decode().strip()
    require(re.fullmatch('[0-9a-f]{40}', sha), '无法确定目标提交')
    base = sha + ':' + fields['目录']
    paths = [*entries, 'LICENSE', 'plugin.json']
    files = {}
    for record in git(repo, 'ls-tree', '-rz', base, '--', *paths).split(b'\0'):
        if not record:
            continue
        header, name = record.decode().split('\t', 1)
        mode, kind, oid = header.split()
        expected = '100755' if name.endswith('.sh') else '100644'
        require(kind == 'blob' and mode == expected and name in paths, '上游文件异常 ' + name)
        files[name] = git(repo, 'cat-file', 'blob', oid)
    require(set(files) == set(paths), '上游缺少文件 ' + str(sorted(set(paths) - set(files))))
    meta = json.loads(files.pop('plugin.json'))
    require(meta['name'] == fields['目录'] and re.fullmatch(r'\d+\.\d+\.\d+[-+.\w]*', meta['version']),
            '上游清单异常')
    require(files.pop('LICENSE') == (root / 'LICENSE').read_bytes() and meta['license'] == 'MIT',
            '许可变化，需要人工复核')
    return sha, meta['version'], files


def compare(repo, ref, fields, entries, root=ROOT):
    old_sha, version, old = snapshot(repo, fields['上游提交'], fields, entries, root)
    require(old_sha == fields['上游提交'] and version == fields['上游版本'] and
            digest(old) == fields['选用校验'], '基准与上游不一致')
    for k, expected in synced(entries, old).items():
        require((root / entries[k][0]).read_bytes() == expected, '原文与固定提交不符 ' + k)
    sha, version, new = snapshot(repo, ref, fields, entries, root)
    changed = [k for k in entries if old[k] != new[k]]
    print(version, sha, '· 选用范围变化', len(changed), '项')
    for k in changed:
        print(entries[k][1], k)
    return sha, version, old, new


def stage(root, dest, fields, entries, sha, version, old, new):
    from build import distribution
    dest = dest.resolve()
    require(not dest.exists() and root not in dest.parents, '请指定工程外尚不存在的候选目录')
    paths = distribution(root)
    doc = (root / RECORD).read_text(encoding='utf-8')
    raw = synced(entries, new)
    doc = doc.replace(fields['上游提交'], sha)
    for name, val in [('上游版本', version), ('选用校验', digest(new)), ('原文校验', digest(raw))]:
        doc = doc.replace(f'- {name} `{fields[name]}`', f'- {name} `{val}`')
    report = ['# 上游变更复核', '', fields['上游提交'] + ' → ' + sha, '',
              '原文和正文原文已在候选更新。适配文件保留本地内容，请核对差异、引用和依赖。']
    for k, (target, mode) in entries.items():
        if old[k] == new[k]:
            continue
        lines = difflib.unified_diff(old[k].decode().splitlines(), new[k].decode().splitlines(),
                                     'a/' + k, 'b/' + k, lineterm='')
        report.extend(['', f'## {mode} · {target}', '', '````diff', *lines, '````'])
    dest.mkdir(parents=True)
    if old != new:
        (dest / 'REVIEW.md').write_text('\n'.join(report) + '\n', encoding='utf-8')
    for path in paths:
        f = dest / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes((root / path).read_bytes())
    for k, body in raw.items():
        target = dest / entries[k][0]
        target.write_bytes(body)
        if target.suffix == '.sh':
            target.chmod(0o755)
    (dest / RECORD).write_text(doc, encoding='utf-8')
    verify(dest)
    print('已生成独立候选，复核清单见 REVIEW.md。' if old != new else '独立候选已生成，选用文件无变化。')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action', choices=['verify', 'check', 'stage'])
    cli.add_argument('--repo', type=Path, help='可信的本地上游 Git 仓库')
    cli.add_argument('--ref', help='目标提交，不指定时检查上游分支或镜像 HEAD')
    cli.add_argument('--dest', type=Path, help='候选目录')
    args = cli.parse_args()
    fields, entries = verify()
    if args.action == 'verify' and not args.repo:
        print('原文校验通过，选用条目', len(entries))
        return
    require(not args.ref or re.fullmatch('[0-9a-f]{40}', args.ref), '请提供完整提交标识')
    if args.action == 'stage':
        require(args.ref and args.dest, 'stage 需要 --ref 和 --dest')
    target = fields['上游提交'] if args.action == 'verify' else args.ref
    with repository(args.repo, fields, target) as (repo, ref):
        result = compare(repo, ref, fields, entries)
        require(not target or result[0] == target, '收到的提交与目标不符')
    if args.action == 'stage':
        stage(ROOT, args.dest, fields, entries, *result)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc))
