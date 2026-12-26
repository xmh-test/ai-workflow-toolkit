# 来源与维护

这里记录上游基准、依赖、改动和同步步骤。选用清单包含 7 个入口、7 条原则、3 个按需流程，以及 1 个审计脚本和 1 份表头模板。[暂未纳入的技能与流程](DEFERRED.md) 单独记录，供后续选用。

## 上游基准

- 作者 Lauren Tan，许可见 [MIT](LICENSE)。
- 仓库 `https://github.com/cursor/plugins`
- 目录 `pstack`
- 分支 `main`
- 上游版本 `0.15.51`
- 上游提交 `3f7f415a493a0d5d42c8a178469f0146e8e7f6a1`
- [查看固定提交中的原始目录](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack)
- 原文校验 `efc9b9bd606722e41244d022b1e6efe6e7ea24ed7a4a21a4c81778ffc292d0a1`
- 选用校验 `8a7c09246e8acf79760fa22a903445e90290f5485070e990cd0a09b707ef878f`

两项 SHA-256 分别覆盖 11 份自动同步后的本地文件和选用的 19 份上游原始文件。摘要包含上游相对路径和对应内容。来源以固定提交为准，校验值用于发现意外改动。

## 选用清单

- **原文**保留完整文件。7 条原则按普通 Markdown 资料分发，另外保留审计脚本和表头模板。
- **正文原文**只移除 Codex 校验器不接受的 `disable-model-invocation: true`，将点名调用策略移到 `agents/openai.yaml`。名称、描述和正文保持上游原样。描述中的斜杠示例沿用上游写法，在 Codex 中使用 `$ai-workflow-toolkit:技能名`。
- **适配**保留本地实现，同步时逐项复核差异。中文名称和调用示例放在 Codex 的界面配置里。

| 本地文件 | 上游相对路径 | 处理 | 使用条件 | 本地改动或适用范围 |
|---|---|---|---|---|
| [sharpen](skills/sharpen/SKILL.md) | `skills/sharpen/SKILL.md` | 正文原文 | 原始任务描述 | 打磨任务范围、方法和验收依据，输出改写后的提示词。 |
| [reframe](skills/reframe/SKILL.md) | `skills/reframe/SKILL.md` | 正文原文 | 原始材料及检索、打开来源的能力 | 比较专业概念和相邻领域实例，仅引用能核实的来源。 |
| [work-quality](skills/work-quality/SKILL.md) | `skills/poteto-mode/SKILL.md` | 适配 | 按交付物使用现有工具 | 保留任务边界、原则选择和结果核验，区分已知差异与推测原因。按需引入复杂任务与决策记录流程。移除固定代理、模型与发版调度。允许自动匹配。 |
| [ketchup](skills/ketchup/SKILL.md) | `skills/ketchup/SKILL.md` | 适配 | 当前会话和已有证据，外部状态需相应读权限 | 保留只读汇报和待决事项，移除对 bro 和指定制图工具的引用。无法核对的状态单独标明。 |
| [reflect](skills/reflect/SKILL.md) | `skills/reflect/SKILL.md` | 适配 | 可见任务记录和获准材料 | 用维护源码替代 Cursor 的复制路径。用户只要建议时停在复盘结论。 |
| [correct](skills/correct/SKILL.md) | `skills/correct/SKILL.md` | 适配 | 至少两次独立实例才能归为重复问题 | 保留从根因到可验证检查的顺序。扩展到文档和数据，加入应放行的对照，取消默认提交和写规则表。 |
| [no-prose](skills/no-prose/SKILL.md) | `skills/no-prose/SKILL.md` | 适配 | 指定的技能或规则材料 | 审查与实施分开，保留交付约定和风险边界。使用本地原则和评估流程。 |
| [prove-it-works](skills/work-quality/references/principle-prove-it-works.md) | `skills/principle-prove-it-works/SKILL.md` | 原文 | 可检查的产物或运行环境 | 按实际交付物验证，未验证项单列。 |
| [sequence-verifiable-units](skills/work-quality/references/principle-sequence-verifiable-units.md) | `skills/principle-sequence-verifiable-units/SKILL.md` | 原文 | 多步工作 | 在可验证的阶段边界停下核对。 |
| [attack-the-premise](skills/work-quality/references/principle-attack-the-premise.md) | `skills/principle-attack-the-premise/SKILL.md` | 原文 | 同一前提下连续失败 | 直接检验共同前提。 |
| [encode-lessons-in-structure](skills/work-quality/references/principle-encode-lessons-in-structure.md) | `skills/principle-encode-lessons-in-structure/SKILL.md` | 原文 | 重复纠正或规则 | 能检查的规则优先落到结构和检查中。 |
| [fix-root-causes](skills/work-quality/references/principle-fix-root-causes.md) | `skills/principle-fix-root-causes/SKILL.md` | 原文 | 复现材料或原始记录 | 入口将追查范围扩展到数据源、假设和转换步骤。 |
| [never-block-on-the-human](skills/work-quality/references/principle-never-block-on-the-human.md) | `skills/principle-never-block-on-the-human/SKILL.md` | 原文 | 当前授权内的可逆步骤 | 入口明确用户指定的停止点。可撤销不代表已获授权。 |
| [guard-the-context-window](skills/work-quality/references/principle-guard-the-context-window.md) | `skills/principle-guard-the-context-window/SKILL.md` | 原文 | 长文或多阶段工作 | 入口优先分批处理，委派需明确授权且环境支持。 |
| [figure-it-out](skills/work-quality/references/figure-it-out.md) | `skills/figure-it-out/SKILL.md` | 适配 | 复杂任务缺少合适流程 | 改为按需流程，保留验收条件、基线、分阶段实验和交接。移除固定代理、模型和强制提交，只要计划时停在执行前。 |
| [show-me-your-work](skills/work-quality/references/show-me-your-work.md) | `skills/show-me-your-work/SKILL.md` | 适配 | 可见记录和真实证据，落盘需可写目录 | 按需记录决策、核对证据并区分已观察结果与推测原因。只读任务在回复中汇报，独立复核需明确授权及可用评审者。移除 Cursor 会话路径和强制跨模型调度。 |
| [log.sh](skills/work-quality/scripts/log.sh) | `skills/show-me-your-work/scripts/log.sh` | 原文 | Bash 及常见命令行工具 | 可选，追加一行 TSV 记录，处理制表符、换行和公式前缀。没有 Bash 时遵循流程中的同等写入要求。 |
| [decision-log-template.tsv](skills/work-quality/references/decision-log-template.tsv) | `skills/show-me-your-work/references/decision-log-template.tsv` | 原文 | 仅在保留决策记录时使用 | 六列表头模板，不含实际记录。 |
| [eval](skills/no-prose/references/eval.md) | `skills/poteto-mode/playbooks/eval.md` | 适配 | 独立试跑环境，主观盲评还需独立评审者 | 保留对照与匿名评审方式。去掉固定模型、arena 及 Cursor 会话路径。无法隔离时仅设计评估或分析既有样本。 |

除工作质量自检外，另外六个入口仅显式调用。七个入口均由 `agents/openai.yaml` 控制调用策略。一般任务无需 Cursor、专用 MCP、额外模型或常驻服务。具体验证需要的文件、软件与权限取决于任务。

## 同步与回退

在克隆或解压后的项目根目录执行。安装预构建包不需要运行这些命令。离线检查与打包使用 Python 3.9 以上版本。比较与创建候选还需要 Git。默认读取上表对应的公开仓库，可在命令中加 `--repo 本地上游仓库` 使用已核实的本地镜像。

1. 运行 `python3 tools/upstream.py verify` 检查原文，再运行 `python3 tools/build.py --check` 核对本地布局和引用。使用 `python3 tools/upstream.py check` 比较上游分支。只有清单内的文件、上游清单和许可会被读取。上游新增技能不会自动加入。
2. 核对目标提交后运行 `python3 tools/upstream.py stage --ref 完整提交标识 --dest ../workflow-next`。使用工程外尚不存在的目录。原目录保持不变。许可变化、源文件消失或基准不符时先人工核查。
3. 选用文件发生变化时，在候选中审阅 `REVIEW.md`。原文和正文原文自动更新，适配条目保持本地内容。逐项核对上游差异、引用和依赖。脚本如有改动，先审阅再试跑。调用字段发生变化时，先核实调用策略再调整转换规则。同步更新本页表格。另行复核暂未纳入清单及其固定链接。确认后将审阅记录移出候选目录。
4. 在候选目录运行 `python3 tools/build.py --check` 和 `python3 -m unittest discover -s tests -v`。使用隔离配置试装，确认只发现七个入口，只有 `work-quality` 允许自动匹配。对改变行为的规则，使用真实样本和不应触发的对照验证。
5. 发版时单独调整插件清单中的本地版本，执行 `python3 tools/package.py ../workflow-release.zip`。核对差异后再将通过验证的文件合入维护目录。保留之前的提交或安装包以便回退。同步工具不安装、不推送，也不替换正在使用的插件。

## 本地变更

### 0.4.0

新增 `sharpen`、`reframe` 和 `ketchup` 三个点名入口。`work-quality` 按需读取 `figure-it-out` 和 `show-me-your-work`，后者随附可选脚本和表头模板。同步工具支持保留技能正文并转换调用设置。现有入口和调用名保持不变。

### 0.3.0

将本地调用名 `poteto-mode` 改为 `work-quality`，中文显示名为「工作质量自检」。原调用名不再注册，已有提示词需改用 `$ai-workflow-toolkit:work-quality`。上游相对路径和校验基准保持不变。增加 [暂未纳入清单](DEFERRED.md)，不会新增技能入口。

### 0.2.0

将原先的 60 个可见技能收敛为 4 个。7 条原则按需引用，22 个内置流程只保留评估。移除全量快照、目录生成器、命令探测器和独立的清单与锁文件。
