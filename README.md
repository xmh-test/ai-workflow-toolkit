# AI Workflow Toolkit

一个独立的 Codex 本地插件库。以 [Lauren Tan 的 pstack](https://github.com/cursor/plugins/tree/main/pstack) 为上游，保留原技能名和工程原则，在 Codex 中按任务调用。可用于分析、写作、开发、验证、审查和改进技能。与其他业务插件分开安装，无需安装 Cursor 或 pstack。

[按工具和能力筛选](docs/tools.html) · [完整依赖表](plugins/ai-workflow-toolkit/TOOLS.md) · [CSV 清单](docs/tools.csv) · [上游锁文件](upstream.lock.json) · [同步手册](docs/SYNC.md)

## 安装

解压整个项目，保留隐藏目录 `.agents/` 和 `.codex-plugin/`，将项目放在长期保留的位置。下面两条命令从本文件所在目录执行。安装后不要随意移动本地插件库。

```sh
codex plugin marketplace add .
codex plugin add ai-workflow-toolkit@ai-workflow-local
codex plugin list
```

本机使用 Codex CLI 0.149.0 验证了本地安装路径。若当前客户端没有 `plugin add`，可先添加本地插件库，再在插件目录中找到 **AI 工作流 · 本地插件库 → AI Workflow Toolkit** 并安装。新会话中从技能选择菜单指定本插件。实际支持的子命令以 `codex plugin --help` 为准。参阅 [OpenAI 插件文档](https://developers.openai.com/plugins/build/plugins)。

## 第一次使用

```text
$ai-workflow-toolkit:poteto-help 我只想核实这个方案的风险，应该用哪个技能？
$ai-workflow-toolkit:poteto-mode 只分析当前改动的影响，列出可复查的证据。
$ai-workflow-toolkit:principle-prove-it-works 在实际导出的文件上核对数据。
$ai-workflow-toolkit:reflect 复盘这次遗漏，列出值得保留的做法，先不改文件。
$ai-workflow-toolkit:correct 这类错误重复出现，给出反例和可自动检查的修正建议。
$ai-workflow-toolkit:no-prose 审查这份工作说明，区分重复内容和必须保留的判断。
$ai-workflow-toolkit:automate-me 从我提供的三份工作样本提炼个人工作模式草案。
$ai-workflow-toolkit:poteto-mode 使用 eval 流程比较两个版本，先确定任务和采用门槛。
```

流程放在 `poteto-mode/playbooks/`。`eval` 是其中之一，使用 `poteto-mode` 调用。当前版保留上游调用偏好，`setup-pstack` 允许隐式选择，其他入口由用户明确选择或在模式内按需读取。安装不会给其他专业插件自动附加规则。需要与业务技能配合时，在同一任务里明确指定两者。

## 工具标记

每个技能的名称显示、说明和正文入口均标出工具条件。流程文件也有相同标记。打开 `docs/tools.html` 可离线筛选，包括原版所用工具、当前替代做法和固定提交的原文链接。

| 标记 | 使用条件 | 示例 |
|---|---|---|
| 通用 | 无指定的外部软件 | 工程原则、reflect、sharpen |
| 按需 | 基本分析可进行，部分核验依赖现场 | correct、no-prose、show-me-your-work |
| 依赖 | 需要特定能力、程序或独立环境才能完成 | tdd、arena、swarm、statechart |
| 平台 | 仅提供跨平台交接说明或模拟设计 | make-bot-ui 的真实 Grok Bot 接入需要 Cursor Routines |

`tools/doctor.py` 用于查看本机可见的候选命令，仅调用 Python 标准库进行 PATH 查询，不登录服务、不运行被检测命令。可见不代表有权限、版本合格或能实际运行。

```sh
python3 tools/doctor.py statechart
python3 tools/doctor.py --level 依赖
python3 tools/doctor.py GitHub --json
```

原生 Cursor 代理、Benny 自动化、PR 监听器和历史扫描脚本保存在原始快照，没有注册到 Codex。多模型审查须有实际独立执行与评审条件，单会话复核应明确说明。`setup-pstack` 在本版提供配置建议，不写 Cursor 全局规则。`statechart` 的原版运行器可能下载组件，使用前请核对版本、输入来源和授权。安装本插件不会自动安装这些软件。

## 来源与维护

- 上游为 `cursor/plugins` 仓库的 `pstack/` 目录。完整版本、提交、目录对象、文件数量与快照 SHA-256 保存在 [upstream.lock.json](upstream.lock.json)，并随插件分发 [UPSTREAM.json](plugins/ai-workflow-toolkit/UPSTREAM.json)。
- [vendor/pstack.zip](vendor/pstack.zip) 为固定提交下原始文件的只读快照。每个条目保留内容和执行位。源版权和许可见 [MIT LICENSE](LICENSE)。本地改编与原版的关系可在[逐项清单](plugins/ai-workflow-toolkit/TOOLS.md)查阅。此项目为独立适配版。
- [src/](src/) 维护中文入口、能力标记和适配流程。[plugins/ai-workflow-toolkit/](plugins/ai-workflow-toolkit/) 是可安装的构建结果。不要在缓存或生成目录里手工定制。
- 查看更新用 `python3 tools/upstream.py check`。新版本先生成独立候选目录，复核后再替换。详见[同步手册](docs/SYNC.md)。

## 本地验证

Python 3.9+ 即可离线构建。同步额外需要 Git。安装预构建版本无需运行构建脚本。

```sh
python3 tools/upstream.py verify
python3 tools/build.py --check
python3 -m unittest discover -s tests -v
```

这些检查覆盖来源、清单、适配边界和构建结果。真实业务表现仍需用匹配的样例和工具验证。
