#!/usr/bin/env python3
"""Fetch the public tree as Git objects, never run upstream code or overwrite a working copy."""
import argparse
import difflib
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://github.com/cursor/plugins'
MODULE = 'pstack'
ARCHIVE = 'vendor/pstack.zip'
LOCK = 'upstream.lock.json'
SHA = re.compile(r'[0-9a-f]{40}')
SKILL = re.compile(r'skills/([a-z0-9-]+)/SKILL\.md')
PLAY = re.compile(r'skills/poteto-mode/playbooks/([a-z0-9-]+)\.md')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


def git_text(repo, *args):
    return git(repo, *args).decode().strip()


def names(files, pattern):
    return sorted(m[1] for name in files if (m := pattern.fullmatch(name)))


def check_name(name):
    p = PurePosixPath(name)
    require(p.parts and not p.is_absolute() and str(p) == name and
            not set(x.lower() for x in p.parts) & {'.git', '..'} and
            not any(c in name for c in '\\:\r\n\t\0'), '拒绝异常路径 ' + name)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def from_git(repo, commit):
    """Read only tracked regular files from the exact pstack tree. Preserve executable bits."""
    require(SHA.fullmatch(commit), '需要完整的 40 位提交标识')
    require(git_text(repo, 'rev-parse', '--verify', commit + '^{commit}') == commit,
            '提交标识不匹配')
    tree = git_text(repo, 'rev-parse', commit + ':' + MODULE)
    rows = []
    for line in git(repo, 'ls-tree', '-rz', tree).split(b'\0'):
        if not line:
            continue
        attr, name = line.decode().split('\t', 1)
        mode, kind, oid = attr.split()
        check_name(name)
        require(kind == 'blob' and mode in ('100644', '100755'), '上游出现非常规文件 ' + name)
        rows.append((name, int(mode, 8), oid))
    ids = ''.join(oid + '\n' for _, _, oid in rows).encode()
    response = io.BytesIO(subprocess.check_output(
        ['git', '-C', str(repo), 'cat-file', '--batch'], input=ids))
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w') as archive:
        for name, mode, oid in rows:
            header = response.readline().decode().split()
            require(header[:2] == [oid, 'blob'], '缺少对象 ' + name)
            data = response.read(int(header[2]))
            require(response.read(1) == b'\n', '读取失败 ' + name)
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = mode << 16
            archive.writestr(info, data)
    raw = buffer.getvalue()
    files = unpack(raw)
    meta = json.loads(files['plugin.json'][0])
    require(meta['name'] == MODULE and meta['version'] ==
            json.loads(files['.cursor-plugin/plugin.json'][0])['version'], '上游清单不一致')
    lock = dict(repository=URL, subdirectory=MODULE, tracking_branch='main',
                version=meta['version'], commit=commit, tree=tree,
                commit_time=git_text(repo, 'show', '-s', '--format=%cI', commit),
                license=meta['license'], archive=ARCHIVE, sha256=digest(raw),
                files=len(files), skills=len(names(files, SKILL)), playbooks=len(names(files, PLAY)))
    return raw, lock, files


def unpack(raw):
    files = {}
    folded = set()
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        for item in archive.infolist():
            check_name(item.filename)
            mode = item.external_attr >> 16
            key = item.filename.casefold()
            require(mode in (0o100644, 0o100755) and key not in folded, '存档路径或模式冲突')
            files[item.filename] = (archive.read(item), mode & 0o777)
            folded.add(key)
    return files


def read(root=ROOT):
    lock = json.loads((root / LOCK).read_text(encoding='utf-8'))
    raw = (root / ARCHIVE).read_bytes()
    require(lock['repository'] == URL and lock['subdirectory'] == MODULE and
            SHA.fullmatch(lock['commit']) and SHA.fullmatch(lock['tree']) and
            digest(raw) == lock['sha256'], '来源或快照校验失败')
    files = unpack(raw)
    meta = json.loads(files['plugin.json'][0])
    require(meta['name'] == MODULE and meta['version'] == lock['version'] ==
            json.loads(files['.cursor-plugin/plugin.json'][0])['version'] and
            lock['files'] == len(files) and lock['skills'] == len(names(files, SKILL)) and
            lock['playbooks'] == len(names(files, PLAY)), '快照清单与锁文件不匹配')
    require(lock['license'] == meta['license'] == 'MIT' and
            files['LICENSE'][0].startswith(b'MIT License'), '许可证需要人工复核')
    return lock, files


def save(root, raw, lock):
    (root / 'vendor').mkdir(exist_ok=True)
    (root / ARCHIVE).write_bytes(raw)
    (root / LOCK).write_text(json.dumps(lock, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def diff(old, new):
    return [(('新增' if k not in old else '删除' if k not in new else '变更'), k)
            for k in sorted(old.keys() | new.keys()) if old.get(k) != new.get(k)]


def textual_diff(old, new):
    for _, key in diff(old, new):
        if not (SKILL.fullmatch(key) or PLAY.fullmatch(key) or key == 'LICENSE' or
                key.endswith(('.json', '.md', '.ts', '.sh', '.yaml'))):
            continue
        before = old.get(key, (b'',))[0].decode('utf-8', 'replace').splitlines()
        after = new.get(key, (b'',))[0].decode('utf-8', 'replace').splitlines()
        yield from difflib.unified_diff(before, after, 'a/' + key, 'b/' + key, lineterm='')


def stage(dest, raw, lock, report, old, new):
    dest = dest.resolve()
    require(not dest.exists() and ROOT not in dest.parents, '请选择工程外尚不存在的候选目录')
    dest.mkdir(parents=True)
    for name in ('tools', 'src', 'tests'):
        shutil.copytree(ROOT / name, dest / name, ignore=shutil.ignore_patterns(
            '__pycache__', '*.pyc', '.DS_Store'), symlinks=True)
    for name in ('.gitignore', '.gitattributes', 'README.md', 'docs/SYNC.md', '.agents/plugins/marketplace.json'):
        (dest / name).parent.mkdir(exist_ok=True, parents=True)
        shutil.copy2(ROOT / name, dest / name)
    save(dest, raw, lock)
    (dest / 'REVIEW.txt').write_text(report + '\n', encoding='utf-8')
    (dest / 'REVIEW.diff').write_text('\n'.join(textual_diff(old, new)), encoding='utf-8')
    print('已生成独立候选目录。复核 REVIEW.txt 和适配层后在候选目录运行 python3 tools/build.py。')


def snapshot(local, ref):
    if local:
        rev = 'HEAD' if ref == 'main' else ref
        sha = git_text(local, 'rev-parse', '--verify', rev + '^{commit}')
        return from_git(local, sha)
    with tempfile.TemporaryDirectory() as td:
        git(td, 'init', '-q')
        git(td, 'remote', 'add', 'origin', URL + '.git')
        git(td, 'config', 'remote.origin.promisor', 'true')
        git(td, 'config', 'remote.origin.partialclonefilter', 'blob:none')
        git(td, '-c', 'protocol.file.allow=never', 'fetch', '--quiet', '--no-tags',
            '--depth=1', '--filter=blob:none', 'origin', 'refs/heads/main' if ref == 'main' else ref)
        head = git_text(td, 'rev-parse', 'FETCH_HEAD')
        # Prefetch the module as a group. No checkout or upstream program is needed.
        git(td, 'archive', '--format=tar', head + ':' + MODULE)
        return from_git(td, head)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['check', 'stage', 'verify'])
    parser.add_argument('--ref', default='main', help='main 或完整提交标识')
    parser.add_argument('--repo', type=Path, help='可信的 cursor/plugins 本地镜像，默认读取其 HEAD')
    parser.add_argument('--dest', type=Path, help='新候选目录，必须位于项目之外')
    args = parser.parse_args()
    old_lock, old = read()
    if args.action == 'verify':
        print('快照校验通过', old_lock['version'], old_lock['commit'], len(old), '个文件')
        return
    require(args.ref == 'main' or SHA.fullmatch(args.ref), '只接受 main 或完整的 40 位提交标识')
    if args.action == 'stage':
        require(args.dest and SHA.fullmatch(args.ref), 'stage 必须指定 --dest 和已核对的 --ref SHA')
        from build import build
        build(check=True)
    if not args.repo and args.ref == 'main':
        tip = git_text(ROOT, 'ls-remote', URL + '.git', 'refs/heads/main').split()[0]
        if tip == old_lock['commit']:
            print('远端 main 与锁定提交一致', tip, '· 上游差异 0 项')
            return
        args.ref = tip
    raw, lock, new = snapshot(args.repo, args.ref)
    require(args.ref == 'main' or lock['commit'] == args.ref, '收到的提交与请求不符')
    changes = diff(old, new)
    report = '\n'.join([
        '原版 ' + old_lock['version'] + '  ' + old_lock['commit'],
        '候选 ' + lock['version'] + '  ' + lock['commit'],
        '上游目录 ' + lock['tree'],
        '上游差异 ' + str(len(changes)) + ' 项',
        *[f'{action}  {name}' for action, name in changes]])
    print(report)
    if args.action == 'stage':
        require(old['LICENSE'] == new['LICENSE'] and lock['license'] == old_lock['license'],
                '许可变化，暂停生成候选版本')
        stage(args.dest, raw, lock, report, old, new)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError, zipfile.BadZipFile, KeyError) as exc:
        raise SystemExit(str(exc))
