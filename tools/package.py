#!/usr/bin/env python3
"""Package the verified local marketplace, including dotfiles and the upstream archive."""
import argparse
import json
from pathlib import Path
import zipfile
from build import NAME, ROOT, LEDGER, build
from upstream import LOCK, ARCHIVE, require


def package(dest):
    build(check=True)
    names = set(json.loads(LEDGER.read_bytes()))
    names.update([ARCHIVE, LOCK, 'generated.json', '.agents/plugins/marketplace.json',
                  'README.md', '.gitignore', '.gitattributes', 'docs/SYNC.md'])
    for directory, extensions in [('src', {'.json', '.csv', '.md'}), ('tools', {'.py'}), ('tests', {'.py'})]:
        names.update(p.relative_to(ROOT).as_posix() for p in (ROOT / directory).rglob('*')
                     if p.is_file() and p.suffix in extensions and '__pycache__' not in p.parts)
    require(not dest.exists(), '目标已存在，请改用新文件名')
    with zipfile.ZipFile(dest, 'x', compression=zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(names):
            f = ROOT / name
            require(f.is_file() and not f.is_symlink() and ROOT in f.resolve().parents, '无效文件 ' + name)
            info = zipfile.ZipInfo(NAME + '/' + name)
            info.create_system = 3
            info.external_attr = (0o100755 if f.stat().st_mode & 0o111 else 0o100644) << 16
            archive.writestr(info, f.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(dest) as archive:
        require(archive.testzip() is None and len(archive.namelist()) == len(names), '压缩包验证失败')
    print(dest.name, len(names), '个文件')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('dest', type=Path)
    try:
        package(cli.parse_args().dest)
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc))
