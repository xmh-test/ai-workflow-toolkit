# AI Workflow Toolkit

面向分析、写作、开发和测试的 Codex 工作流插件。对需要交付成果的任务，按需检查范围和结果。需要改进工作方式时，再单独复盘、纠错或精简说明。

## 安装

完整解压，保留隐藏目录，在本文件所在目录执行。安装后保留该目录。

```sh
codex plugin marketplace add .
codex plugin add ai-workflow-toolkit@ai-workflow-local
codex plugin list
```

## 使用

| 入口 | 适合的任务 | 调用方式 |
|---|---|---|
| [poteto-mode](plugins/ai-workflow-toolkit/skills/poteto-mode/SKILL.md) | 检查目标、分步执行和核验交付物 | 可自动匹配，也可点名 |
| [reflect](plugins/ai-workflow-toolkit/skills/reflect/SKILL.md) | 从一次任务中提炼长期有用的改进建议 | 点名 |
| [correct](plugins/ai-workflow-toolkit/skills/correct/SKILL.md) | 针对重复错误设计能验证的预防措施 | 点名 |
| [no-prose](plugins/ai-workflow-toolkit/skills/no-prose/SKILL.md) | 审查和精简工作规则，按需评估改动 | 点名 |

```text
$ai-workflow-toolkit:poteto-mode 根据这两张表写一份周报，核对关键数字。
$ai-workflow-toolkit:reflect 复盘刚才的返工，只给建议。
$ai-workflow-toolkit:correct 这两次导出都漏列了，定位共同原因并给出检查样例。
$ai-workflow-toolkit:no-prose 审查这份技能，先区分可自动检查的规则与需要判断的规则。
$ai-workflow-toolkit:no-prose 只用 eval 为两版说明设计对照评估，暂不试跑。
```

专业技能继续负责业务规则和格式。七条原则与评估流程按需读取，不单独出现在技能菜单里。

[来源、版本、依赖、改动和同步步骤](plugins/ai-workflow-toolkit/UPSTREAM.md) · [MIT 许可](LICENSE)
