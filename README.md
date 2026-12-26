# AI Workflow Toolkit

面向分析、写作、开发和测试的 Codex 工作流插件。7 个入口覆盖任务澄清、执行验证、进度汇报和复盘改进。工作质量自检可以自动匹配，其余 6 个入口按名称调用。

## 安装

### 从 GitHub 安装（推荐）

请先安装 Git 和支持 `codex plugin` 的 Codex CLI。依次执行以下两条命令，第一条添加插件市场，第二条安装插件。

```sh
codex plugin marketplace add xmh-test/ai-workflow-toolkit
codex plugin add ai-workflow-toolkit@ai-workflow-toolkit
```

Codex 通过 HTTPS 读取公开仓库的默认分支（当前为 `main`），无需登录 GitHub 或配置 SSH 密钥。第二条命令使用 `插件名@市场名` 格式，两个名称都是 `ai-workflow-toolkit`。

### 从本地目录安装（备用）

两种安装方式共用同一个市场名，任选一种即可。使用压缩包时完整解压，保留隐藏目录 `.agents`。在本文件所在目录执行以下命令，安装后保留该目录。

```sh
codex plugin marketplace add .
codex plugin add ai-workflow-toolkit@ai-workflow-toolkit
```

### 从旧市场迁移

如果 `codex plugin list` 显示 `ai-workflow-toolkit@ai-workflow-local`，先执行上面的两条 GitHub 安装命令。已有技能的调用名保持不变。

如果第一条命令提示旧市场 `ai-workflow-local` 已添加，说明 Codex 复用了旧来源。此时显式指定 `main` 分支，再安装插件。

```sh
codex plugin marketplace add xmh-test/ai-workflow-toolkit --ref main
codex plugin add ai-workflow-toolkit@ai-workflow-toolkit
```

运行 `codex plugin list`，确认新条目 `ai-workflow-toolkit@ai-workflow-toolkit` 显示 `installed, enabled` 后，再移除旧插件和旧市场。

```sh
codex plugin remove ai-workflow-toolkit@ai-workflow-local
codex plugin marketplace remove ai-workflow-local
```

### 更新从 GitHub 安装的插件

已通过 GitHub 安装的用户只需刷新市场快照，再从新快照安装插件。

```sh
codex plugin marketplace upgrade ai-workflow-toolkit
codex plugin add ai-workflow-toolkit@ai-workflow-toolkit
```

### 验证安装

运行 `codex plugin list` 查看版本，确认 `ai-workflow-toolkit@ai-workflow-toolkit` 显示 `installed, enabled`。如需核对安装来源，运行 `codex plugin marketplace list --json` 查看 `ai-workflow-toolkit` 对应的地址。

新建 Codex 对话，输入以下示例。

```text
$ai-workflow-toolkit:work-quality 已支付订单金额为 132.40、89.10、28.50 元，另有一笔已退款订单 17.55 元。草稿写着已支付 4 笔，共 267.55 元。请只统计已支付订单，核对草稿并说明差异。
```

预期结果为已支付 3 笔，共 250.00 元。草稿多计 1 笔、17.55 元，差额与退款金额一致。

还可以点名 `$ai-workflow-toolkit:sharpen`，要求改写「帮我检查一份周报」。应返回改写后的提示词，说明如何从原始记录独立核对结果，停在改写阶段。

## 使用

| 入口 | 适合的任务 | 调用方式 |
|---|---|---|
| [sharpen](plugins/ai-workflow-toolkit/skills/sharpen/SKILL.md)（打磨提示词） | 任务明确时，补齐原始材料、专业方法和独立验收依据，保留原有范围 | 点名 |
| [reframe](plugins/ai-workflow-toolkit/skills/reframe/SKILL.md)（重新定义问题） | 还不确定问题属于哪个领域时，用专业术语和相邻领域实例重述问题。需能打开链接核实来源 | 点名 |
| [work-quality](plugins/ai-workflow-toolkit/skills/work-quality/SKILL.md)（工作质量自检） | 检查目标、分步执行和核验交付物 | 可自动匹配，也可点名 |
| [ketchup](plugins/ai-workflow-toolkit/skills/ketchup/SKILL.md)（进度与待决事项） | 只读汇报本轮变化、验证结果和仍需用户做的决定 | 点名 |
| [reflect](plugins/ai-workflow-toolkit/skills/reflect/SKILL.md) | 从一次任务中提炼长期有用的改进建议 | 点名 |
| [correct](plugins/ai-workflow-toolkit/skills/correct/SKILL.md) | 针对重复错误设计能验证的预防措施 | 点名 |
| [no-prose](plugins/ai-workflow-toolkit/skills/no-prose/SKILL.md) | 审查和精简工作规则，按需评估改动 | 点名 |

```text
$ai-workflow-toolkit:sharpen 改写「帮我核对周报里的退款金额」，先不要执行核对。
$ai-workflow-toolkit:reframe 同一订单重试时偶尔重复记账。请用专业概念重述，列出可核实的相邻领域实例。
$ai-workflow-toolkit:work-quality 根据这两张表写一份周报，核对关键数字。
$ai-workflow-toolkit:ketchup 我离开后有什么进展？还有哪些事需要我决定？
$ai-workflow-toolkit:reflect 复盘刚才的返工，只给建议。
$ai-workflow-toolkit:correct 这两次导出都漏列了，定位共同原因并给出检查样例。
$ai-workflow-toolkit:no-prose 审查这份技能，先区分可自动检查的规则与需要判断的规则。
```

## 按需流程

3 个流程由相应入口按需读取，不单独注册。可以在请求里写明流程名。

| 流程 | 使用时机 | 调用示例 |
|---|---|---|
| [figure-it-out](plugins/ai-workflow-toolkit/skills/work-quality/references/figure-it-out.md) | 复杂任务缺少现成方法，先明确验收条件、基准和优先验证的风险 | `$ai-workflow-toolkit:work-quality 用 figure-it-out 设计多份台账的合并方案，先不执行。` |
| [show-me-your-work](plugins/ai-workflow-toolkit/skills/work-quality/references/show-me-your-work.md) | 长任务需要事后复核，记录关键决定、依据和结果。只读任务只在回复里说明 | `$ai-workflow-toolkit:work-quality 核对台账，用 show-me-your-work 保存本地决策记录。` |
| [eval](plugins/ai-workflow-toolkit/skills/no-prose/references/eval.md) | 比较两版规则的实际效果 | `$ai-workflow-toolkit:no-prose 用 eval 设计对照评估，暂不试跑。` |

普通任务不生成审计文件。需要留存时，记录默认保存在工作目录，未经要求不提交。日常进度汇报直接使用 `ketchup` 即可。

## 工作原则何时使用

原则按任务需要读取。安装插件不会把 7 条原则设为所有对话的全局规则。`work-quality` 是唯一允许自动匹配的入口，处理多步骤、有明确交付物的任务时也可以直接点名。其他入口能独立查阅相关原则，无需先运行 `work-quality`。

| 入口 | 可直接引用的工作原则 |
|---|---|
| `work-quality` | 全部 7 条按需选用，涵盖授权内自主推进、分步验证、上下文管理、追查根因、检验共同假设、将经验转为检查、核实真实产物 |
| `correct` | 追查根因、将经验转为检查 |
| `no-prose` | 将经验转为检查。评估规则改动时还可按需读取 `eval` |
| `sharpen`、`reframe`、`ketchup`、`reflect` | 各自独立运行，不直接引用原则文件 |

使用其他专业插件时，原有业务规则与格式仍由专业技能负责。需要同时核对交付物时，可以在同一条请求里点名 `$ai-workflow-toolkit:work-quality` 和专业技能。举例来说，生成测试用例后可以要求重新打开导出文件，核对必填列和用例总数。

[来源、版本、依赖、改动和同步步骤](plugins/ai-workflow-toolkit/UPSTREAM.md) · [暂未纳入的技能与流程](plugins/ai-workflow-toolkit/DEFERRED.md) · [MIT 许可](LICENSE)
