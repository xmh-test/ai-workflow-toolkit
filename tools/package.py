#!/usr/bin/env python3
"""Create a reproducible marketplace archive from checked files only."""
import argparse
from pathlib import Path
import zipfile
from build import ROOT, PLUGIN, distribution
from upstream import require


def package(dest, root=ROOT):
    paths = distribution(root)
    with zipfile.ZipFile(dest, 'x') as out:
        for p in paths:
            info = zipfile.ZipInfo(PLUGIN.name + '/' + p.as_posix())
            info.create_system = 3
            info.external_attr = (0o100755 if p.suffix == '.sh' else 0o100644) << 16
            out.writestr(info, (root / p).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(dest) as check:
        require(check.testzip() is None and len(check.namelist()) == len(paths), '压缩包校验失败')
    print(dest.name, len(paths), '个文件')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('dest', type=Path)
    try:
        package(cli.parse_args().dest)
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(str(exc))
