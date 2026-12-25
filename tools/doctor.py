#!/usr/bin/env python3
"""Read-only PATH hints. No installs, version probes, credential reads or network calls."""
import argparse
import json
from pathlib import Path
import shutil
import sys
from catalog import read_table


CATALOG = Path(__file__).resolve().parents[1] / 'src/catalog.csv'
LIMITS = '只查 PATH，不运行任何命令。候选命令可互为替代或属于上游，不代表全部必需。版本、权限、模型、服务和运行结果仍需单独核验。'


def lookup(rows, query, level):
    filtered = [r for r in rows if not level or r['level'] == level]
    query = query.strip().lstrip('$').removeprefix('ai-workflow-toolkit:').casefold()
    exact = [r for r in filtered if r['key'] == query]
    matched = exact or [r for r in filtered if
                        query in ' '.join(r[k] for k in ('title', 'group', 'key', 'purpose', 'needs',
                                                         'upstream', 'probes')).casefold()]
    for row in matched:
        cmds = [s for s in row['probes'].split(',') if s]
        yield dict(key=row['key'], title=row['title'], kind='流程' if row['group'] == '流程' else '技能', level=row['level'],
                   needs=row['needs'], upstream=row['upstream'],
                   path={s: bool(shutil.which(s)) for s in cmds})


def main():
    parser = argparse.ArgumentParser(description=LIMITS)
    parser.add_argument('query', nargs='?', default='', help='技能、流程、工具名或关键词')
    parser.add_argument('--level', choices=['通用', '按需', '依赖', '平台'])
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    matches = list(lookup(read_table(CATALOG), args.query, args.level))
    if args.json:
        print(json.dumps(dict(note=LIMITS, matches=matches), ensure_ascii=False, indent=2))
    else:
        print(LIMITS)
        for row in matches:
            print(f"\n[{row['level']} · {row['kind']}] {row['key']} · {row['title']}")
            print(row['needs'])
            if row['upstream']:
                print('上游与适配 ·', row['upstream'])
            if row['path']:
                print('命令 ·', '，'.join(k + (' 可见' if v else ' 未找到') for k, v in row['path'].items()))
        print('\n匹配', len(matches), '项')
    return 0 if matches else 1


if __name__ == '__main__':
    sys.exit(main())
