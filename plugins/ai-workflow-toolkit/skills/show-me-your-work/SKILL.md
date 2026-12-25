---
name: show-me-your-work
description: "【按需】为重要选择保留简短的事实、选项、证据及验证结论。随包 log.sh 需 Bash、date、tr 等常用命令。无 Bash 可使用 TSV 模板"
---

**按需 · 记录决策依据**　随包 log.sh 需 Bash、date、tr 等常用命令。无 Bash 可使用 TSV 模板

# 保留可复核的决策记录

用[六列表头](references/decision-log-template.tsv)保留关键里程碑。只记外部可核验的决策摘要、公开依据、证据位置和结果。不要记录私密思考、原始对话、密钥或敏感地址。普通进度询问直接在回复中摘要即可。

在用户指定的输出区域创建本次独立记录。先检查已有文件表头，再从本技能目录调用随包脚本，每条决定一次。

```sh
bash scripts/log.sh "$LOG" "$PHASE" "$DECISION" "$REASON" "$EVIDENCE" "$RESULT"
```

没有 Bash 时沿用模板，单元格内制表符和换行替换为空格，防止以公式字符开头的文本被表格执行。回读检查表头、条数和证据指向。记录不自动发布或提交。
