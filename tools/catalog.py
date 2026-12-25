"""Dependency directory for installed agents and an offline viewer for users."""
from html import escape as esc

LEGEND = {
    '通用': '无指定外部软件',
    '按需': '只有特定步骤要工具',
    '依赖': '完整结果需要工具或独立环境',
    '平台': '外部平台专属，当前仅交接'
}


def render_md(rows, lock, extras):
    out = ['# 工作流与工具清单', '',
           f"基于 [pstack {lock['version']}]({lock['repository']}/tree/{lock['commit']}/pstack) · "
           f"{lock['skills']} 个技能 · {lock['playbooks']} 个内置流程。链接按提交固定。",
           '', ' · '.join('**' + k + '** ' + v for k, v in LEGEND.items()),
           '', '使用 `$ai-workflow-toolkit:poteto-mode` 选择流程，或用 `$ai-workflow-toolkit:技能名` 指定单项。只有 setup-pstack 允许由模型隐式选用。其他入口沿用上游的显式调用约定，也可由已选工作模式按相对路径读取。',
           '', '工具列讲的是使用条件。不得擅自安装依赖、扩大数据访问、启用云代理或执行外部写入。无法完成某项检查时指出缺口。']
    for title in dict.fromkeys(r['group'] for r in rows):
        out.extend(['', '## ' + title, '', '| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |',
                    '|---|---|---|---|---|'])
        for r in rows:
            if r['group'] == title:
                out.append(f"| [{r['title']}]({r['path']}) `{r['key']}` | {r['level']} | "
                           f"{r['needs']} | {r['upstream'] or '—'} | [{r['mode']}]({r['url']}) |")
    out += ['', '## 外部组件与未注册的自动化', '']
    for item in extras:
        out.append('- **' + item['项目'] + '**　' + item['依赖与状态'])
    out += ['', '原文表示保留上游正文及本地入口提示。适配表示使用本地维护的等价流程或平台交接说明。链接均指向上游对应原始文件。']
    return '\n'.join(out) + '\n'


def render_html(rows, lock, extras):
    def row(r):
        key = r['key']
        call = '$ai-workflow-toolkit:' + key if r['kind'] == '技能' else '$ai-workflow-toolkit:poteto-mode ' + key
        return f"""<tr data-group="{esc(r['group'])}" data-level="{esc(r['level'])}" data-kind="{r['kind']}">
        <td><span class="tag t{list(LEGEND).index(r['level'])}">{r['level']}</span><small>{esc(r['group'])}</small></td>
        <td><b>{esc(r['title'])}</b><code>{esc(call)}</code><p>{esc(r['purpose'])}</p></td>
        <td>{esc(r['needs'])}{'<p>上游 · '+esc(r['upstream'])+'</p>' if r['upstream'] else ''}</td>
        <td><a href="{esc(r['url'])}" target="_blank" rel="noopener">原文件 ↗</a><small>{'保留正文' if r['mode']=='原文' else '本地适配'}</small></td></tr>"""
    buttons = '<button class="on" aria-pressed="true" data-kind="">全部</button>' + ''.join(
        f'<button data-kind="{k}" aria-pressed="false">{k} · {sum(r["level"]==k for r in rows)}</button>'
        for k in LEGEND)
    groups = ''.join(f'<option>{esc(g)}</option>' for g in dict.fromkeys(r['group'] for r in rows))
    return (TEMPLATE.replace('@ROWS@', ''.join(row(r) for r in rows))
            .replace('@VERSION@', esc(lock['version'])).replace('@SHA@', esc(lock['commit'][:10]))
            .replace('@SKILLS@', str(lock['skills'])).replace('@PLAYS@', str(lock['playbooks']))
            .replace('@BUTTONS@', buttons).replace('@GROUPS@', groups)
            .replace('@NOTE@', '　 /　'.join(k + ' · ' + v for k,v in LEGEND.items()))
            .replace('@EXTRAS@', ''.join('<p><b>' + esc(x['项目']) + '</b>　' + esc(x['依赖与状态']) +
                                         '</p>' for x in extras)))


TEMPLATE = """<!doctype html>
<html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>工作流与工具清单 · AI Workflow Toolkit</title><link rel="icon" href="data:,">
<style>
*{box-sizing:border-box}body{margin:0;color:#182e30;background:#f6f7f3;font:15px/1.65 system-ui,"PingFang SC",sans-serif}
main,header>div{max-width:1200px;margin:auto;padding:30px 4%}header{background:#123d3b;color:white;border-top:5px solid #c6eb86}
header span{font:600 12px monospace;letter-spacing:2px;color:#c6eb86}h1{font-size:clamp(24px,4vw,36px);margin:10px 0 3px;letter-spacing:1px}header p{color:#d0e8df;font-size:14px;margin:3px 0}
input,select,button{font:inherit;color:inherit;background:white;padding:9px 14px;border:1px solid #cdd7d2;border-radius:7px}
input{flex:1;min-width:180px}button{cursor:pointer;padding:6px 12px;font-size:14px}button:hover,button.on{background:#155d53;color:white}
nav,.bar{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin:0 0 12px}#total{margin-left:auto;font-size:14px}
small,.hint,td p{color:#536a68;font-size:13px}.hint{margin:14px 0}.wrap{overflow:auto;border-radius:10px;border:1px solid #dbe1d8}
table{border-collapse:collapse;width:100%;background:#fff;text-align:left;min-width:720px}
th{background:#e5ece5;font-weight:600;font-size:14px}td,th{padding:16px 18px;vertical-align:top;border-bottom:1px solid #e7ece5}
td:nth-child(1),td:nth-child(4){width:12%;white-space:nowrap}td:nth-child(2){width:34%}tr:hover{background:#fbfcf5}
code{color:#176358;font:13px/1.45 ui-monospace,monospace;word-break:break-all}td p{margin:5px 0 0}td a{color:#0d665a;font-size:14px}code,small{display:block;margin-top:4px}
.tag{display:inline-block;border-radius:5px;padding:2px 9px;font-weight:600;font-size:13px}.t0{background:#def3df;color:#21683d}.t1{background:#e2effd;color:#26578b}.t2{background:#fff0cc;color:#7c5610}.t3{background:#f6e2ee;color:#893466}
details{background:#e7eee8;border-radius:8px;margin:22px 0;padding:14px 20px}summary{font-weight:600;cursor:pointer}
@media(max-width:750px){table,tbody,tr,td{display:block;min-width:0}thead,tr[hidden]{display:none}
tr{padding:14px;border-bottom:1px solid #ceded7}td,td:nth-child(n){padding:4px 0;width:auto;border:0}
td small{display:inline;margin-left:7px}.bar input{flex-basis:100%}nav{gap:5px}button{padding:5px 9px}}
</style>
<header><div><span>AI WORKFLOW TOOLKIT　/　CODEX</span><h1>工作流与工具清单</h1>
<p>pstack @VERSION@　·　@SHA@　 /　@SKILLS@ 个技能　 /　@PLAYS@ 个内置流程</p></div></header>
<main><div class="bar"><input type="search" id="q" placeholder="搜索用途、命令或软件，如 Git、复盘、Lean" aria-label="搜索"><select id="kind" aria-label="类型"><option value="">所有类型</option><option value="技能">只看技能</option><option value="流程">只看流程</option></select><select id="group" aria-label="分组"><option value="">所有分组</option>@GROUPS@</select></div>
<nav>@BUTTONS@<span id="total" role="status"></span></nav>
<div class="hint">@NOTE@</div>
<div class="wrap"><table><thead><tr><th>工具条件</th><th>名称与调用方式</th><th>需要准备什么</th><th>上游对照</th></tr></thead><tbody>@ROWS@</tbody></table></div>
<p id="empty" hidden>未匹配到结果。请清空搜索或切换分组。</p>
<details><summary>配套工具、代理与未注册的自动化</summary>@EXTRAS@</details>
<p class="hint">本页可离线筛选。标记说明运行条件，不代表设备已经具备权限或软件。点击原文件会打开固定版本的 GitHub 页面。</p></main>
<script>
const q=document.querySelector('#q'), group=document.querySelector('#group'), rows=[...document.querySelectorAll('tbody tr')], buttons=[...document.querySelectorAll('button')];
const kind=document.querySelector('#kind');
let level='';
function filter(){
  const query=q.value.trim().toLowerCase();let count=0;
  for (const row of rows){
    row.hidden=Boolean((kind.value && kind.value!==row.dataset.kind) || (level && level!==row.dataset.level) || (group.value && group.value!==row.dataset.group) || !row.textContent.toLowerCase().includes(query));
    if(!row.hidden) count++;
  }
  document.querySelector('#total').textContent=count+' / '+rows.length+' 项';
  document.querySelector('#empty').hidden=!!count;
}
for(const b of buttons)b.onclick=()=>{level=b.dataset.kind; for(const t of buttons){t.classList.toggle('on',t===b);t.setAttribute('aria-pressed',String(t===b))}filter()};
q.oninput=group.onchange=kind.onchange=filter;filter();
</script></html>
"""
