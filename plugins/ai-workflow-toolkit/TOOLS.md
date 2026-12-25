# 技能与流程索引

基于 [pstack 0.15.51](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack) · 60 个技能 · 22 个内置流程。

用 `$ai-workflow-toolkit:poteto-mode` 选择流程，或用 `$ai-workflow-toolkit:技能名` 指定单项。只有 setup-pstack 允许由模型隐式选用。其他入口可由已选工作模式按相对路径读取。

需要了解外部工具、使用条件和逐项改动时，按标识查询 [CSV 清单](TOOLS.csv)。

## 原则·核心

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [最小必要改动](skills/principle-laziness-protocol/SKILL.md) | `principle-laziness-protocol` | 控制修改规模，先判断能否删去多余代码或步骤 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-laziness-protocol/SKILL.md) |
| [基础设计](skills/principle-foundational-thinking/SKILL.md) | `principle-foundational-thinking` | 选择核心数据结构，确认并发参与方究竟共享哪些状态 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-foundational-thinking/SKILL.md) |
| [从第一性原理重新设计](skills/principle-redesign-from-first-principles/SKILL.md) | `principle-redesign-from-first-principles` | 需求改变时检查旧前提是否仍成立，比较从头设计的结构 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-redesign-from-first-principles/SKILL.md) |
| [质疑前提](skills/principle-attack-the-premise/SKILL.md) | `principle-attack-the-premise` | 相同前提下连续修复失败时，单独验证该前提 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-attack-the-premise/SKILL.md) |
| [先精简再扩展](skills/principle-subtract-before-you-add/SKILL.md) | `principle-subtract-before-you-add` | 扩展功能前先识别冗余校验、无用引用和重复实现 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-subtract-before-you-add/SKILL.md) |
| [降低理解成本](skills/principle-minimize-reader-load/SKILL.md) | `principle-minimize-reader-load` | 让维护者少追踪隐式状态、层层转发与过长作用域 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-minimize-reader-load/SKILL.md) |
| [围绕目标推进](skills/principle-outcome-oriented-execution/SKILL.md) | `principle-outcome-oriented-execution` | 分阶段迁移时对齐目标状态，避免短命的过渡代码 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-outcome-oriented-execution/SKILL.md) |
| [体验优先](skills/principle-experience-first/SKILL.md) | `principle-experience-first` | 产品范围或交互存在取舍时，优先保障用户的完整体验 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-experience-first/SKILL.md) |
| [比较备选设计](skills/principle-exhaust-the-design-space/SKILL.md) | `principle-exhaust-the-design-space` | 面对未知设计，制作少量可比较的原型再决定 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-exhaust-the-design-space/SKILL.md) |
| [构建复用工具](skills/principle-build-the-lever/SKILL.md) | `principle-build-the-lever` | 把重复手工操作和验证转成可复跑的方法或工具 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-build-the-lever/SKILL.md) |

## 原则·架构

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [领域建模](skills/principle-model-the-domain/SKILL.md) | `principle-model-the-domain` | 状态与分支分散时，建立统一的领域数据结构 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-model-the-domain/SKILL.md) |
| [边界校验](skills/principle-boundary-discipline/SKILL.md) | `principle-boundary-discipline` | 在配置、命令行及外部输入边界处理校验和错误 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-boundary-discipline/SKILL.md) |
| [类型约束](skills/principle-type-system-discipline/SKILL.md) | `principle-type-system-discipline` | 设计接口和类型时限制非法状态，覆盖全部合法分支 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-type-system-discipline/SKILL.md) |
| [操作幂等](skills/principle-make-operations-idempotent/SKILL.md) | `principle-make-operations-idempotent` | 设计重试和生命周期操作，让中断重跑收敛到同一结果 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-make-operations-idempotent/SKILL.md) |
| [迁移调用方](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | `principle-migrate-callers-then-delete-legacy-apis` | 替换内部接口时，核验调用方迁移与旧接口退出条件 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) |
| [隔离共享状态](skills/principle-separate-before-serializing-shared-state/SKILL.md) | `principle-separate-before-serializing-shared-state` | 并发工作前先拆分共享写入目标，再决定是否串行 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) |

## 原则·验证

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [真实结果验证](skills/principle-prove-it-works/SKILL.md) | `principle-prove-it-works` | 交付前核验真实产物、执行路径、数据值或实际差异 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-prove-it-works/SKILL.md) |
| [定位根因](skills/principle-fix-root-causes/SKILL.md) | `principle-fix-root-causes` | 从现象向前追踪第一处偏差，查证形成错误的机制 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-fix-root-causes/SKILL.md) |
| [按可验证单元推进](skills/principle-sequence-verifiable-units/SKILL.md) | `principle-sequence-verifiable-units` | 将复杂变更拆成可以分别复核的小步骤 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-sequence-verifiable-units/SKILL.md) |
| [验证可观察行为](skills/principle-test-behavior-not-implementation/SKILL.md) | `principle-test-behavior-not-implementation` | 选用外部可观察结果，让内部重构不破坏正确的测试 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) |
| [解释测量结果](skills/principle-explain-the-number/SKILL.md) | `principle-explain-the-number` | 发布数据前确认限制因素、测量对象和潜在干扰 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-explain-the-number/SKILL.md) |

## 原则·协作

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [控制上下文](skills/principle-guard-the-context-window/SKILL.md) | `principle-guard-the-context-window` | 处理长文件和多阶段任务时划分范围，保留关键信息 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-guard-the-context-window/SKILL.md) |
| [减少无谓等待](skills/principle-never-block-on-the-human/SKILL.md) | `principle-never-block-on-the-human` | 在既有授权内自主推进可逆工作，识别不可逆操作 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-never-block-on-the-human/SKILL.md) |

## 原则·改进

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [把经验落实到机制](skills/principle-encode-lessons-in-structure/SKILL.md) | `principle-encode-lessons-in-structure` | 将反复遇到的问题转成数据约束、检查或回归测试 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) |

## 调度

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [工作模式](skills/poteto-mode/SKILL.md) | `poteto-mode` | 按任务选择原则、专项技能与流程，核实交付证据 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/SKILL.md) |
| [技能导航](skills/poteto-help/SKILL.md) | `poteto-help` | 根据要交付的结果推荐技能、查看流程与限制 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-help/SKILL.md) |
| [能力配置](skills/setup-pstack/SKILL.md) | `setup-pstack` | 核对可用模型、执行能力和现有配置，给出角色分配建议 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/setup-pstack/SKILL.md) |
| [设计新流程](skills/figure-it-out/SKILL.md) | `figure-it-out` | 现有流程不适用时，为复杂任务设计可审计的执行路径 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/figure-it-out/SKILL.md) |

## 设计

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [架构比较](skills/architect/SKILL.md) | `architect` | 在编码前比较数据结构、模块职责与调用方接口 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/architect/SKILL.md) |
| [TypeScript 设计规范](skills/typescript-best-practices/SKILL.md) | `typescript-best-practices` | 审阅或编辑 TypeScript 和 TSX 时选用类型约束与边界模式 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/typescript-best-practices/SKILL.md) |
| [注释审查](skills/no-comments/SKILL.md) | `no-comments` | 独立核实冗余注释、过时描述和可执行约束 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-comments/SKILL.md) |

## 理解

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [解释实现](skills/how/SKILL.md) | `how` | 解释代码现在如何工作，定位职责、调用路径与扩展位置 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/how/SKILL.md) |
| [追溯决策](skills/why/SKILL.md) | `why` | 从变更记录解释设计动机、历史回归和阈值来源 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/why/SKILL.md) |
| [复述目标](skills/in-your-own-words/SKILL.md) | `in-your-own-words` | 用自己的话确认用户的目标、问题及预期结果 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/in-your-own-words/SKILL.md) |
| [优化任务描述](skills/sharpen/SKILL.md) | `sharpen` | 结合原始材料、专业方法与独立验收依据改写提示词 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/sharpen/SKILL.md) |
| [核实专业术语](skills/reframe/SKILL.md) | `reframe` | 从相邻领域找到专业术语，核查出处并重写需求 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reframe/SKILL.md) |
| [恢复工作上下文](skills/recall/SKILL.md) | `recall` | 从限定的历史记录和当前状态恢复某一主题的进展 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/recall/SKILL.md) |
| [讲解原理](skills/teach/SKILL.md) | `teach` | 用实现路径与决策证据说明一个概念或系统 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/teach/SKILL.md) |

## 协作

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [多方案评选](skills/arena/SKILL.md) | `arena` | 为相同任务产生独立候选，匿名比较并整合经验证的优点 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/arena/SKILL.md) |
| [并行分工](skills/swarm/SKILL.md) | `swarm` | 将工作拆成互不干扰的分片，核对每份报告与汇总结论 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/swarm/SKILL.md) |
| [质疑式审查](skills/interrogate/SKILL.md) | `interrogate` | 独立质疑一份变更，用可复现实验筛选真实问题 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/interrogate/SKILL.md) |

## 验证

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [变更影响分析](skills/blast-radius/SKILL.md) | `blast-radius` | 从一处改动追查外部调用与不变量，验证潜在回归 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/blast-radius/SKILL.md) |
| [基准测量复核](skills/benchmark-checklist/SKILL.md) | `benchmark-checklist` | 审查性能数据、限制因素、误差及端到端意义 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/benchmark-checklist/SKILL.md) |
| [先复现后修复](skills/tdd/SKILL.md) | `tdd` | 局部测试成本可控时先运行失败样例，再修复并复跑 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/tdd/SKILL.md) |
| [建立项目验证技能](skills/create-verification-skill/SKILL.md) | `create-verification-skill` | 按真实用户流程生成可复跑的项目验证技能与功能索引 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-verification-skill/SKILL.md) |
| [维护项目验证技能](skills/maintain-verification-skill/SKILL.md) | `maintain-verification-skill` | 对照源码和真实运行记录修正功能索引与执行路径 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-verification-skill/SKILL.md) |
| [建立形式化验证](skills/create-formal-verification-skill/SKILL.md) | `create-formal-verification-skill` | 选择具体性质，建立有范围约束且可重跑的形式化验证 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-formal-verification-skill/SKILL.md) |
| [更新形式化验证](skills/maintain-formal-verification-skill/SKILL.md) | `maintain-formal-verification-skill` | 对照实现变化检查模型、性质、工具链与证明是否仍有效 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-formal-verification-skill/SKILL.md) |
| [验证并绘制状态图](skills/statechart/SKILL.md) | `statechart` | 把 TLA+ 模型或 Lean 4 证明转为带反例或缺口的图 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/SKILL.md) |

## 改进

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [复盘经验](skills/reflect/SKILL.md) | `reflect` | 从当前任务的纠正与遗漏中提出长期有效的改进建议 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reflect/SKILL.md) |
| [防止重复错误](skills/correct/SKILL.md) | `correct` | 从已复现的重复错误建立约束和可验证的回归检查 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/correct/SKILL.md) |
| [精简技能规则](skills/no-prose/SKILL.md) | `no-prose` | 识别重复说明、可机械执行规则及依赖判断的指令 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-prose/SKILL.md) |
| [提炼个人工作方式](skills/automate-me/SKILL.md) | `automate-me` | 从已授权材料整理稳定偏好，起草个人工作模式 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/automate-me/SKILL.md) |

## 沟通

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [记录决策依据](skills/show-me-your-work/SKILL.md) | `show-me-your-work` | 为重要选择保留简短的事实、选项、证据及验证结论 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/show-me-your-work/SKILL.md) |
| [同步当前进度](skills/ketchup/SKILL.md) | `ketchup` | 说明自上次用户消息以来完成的事项和仍待决定的问题 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup/SKILL.md) |
| [生成进展短片](skills/ketchup-video/SKILL.md) | `ketchup-video` | 将当前进度和现有证据组织成有字幕的无声短片 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup-video/SKILL.md) |
| [技术写作](skills/technical-writing/SKILL.md) | `technical-writing` | 按读者与任务组织技术文档、教程、参考和变更说明 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/technical-writing/SKILL.md) |
| [精简文字](skills/unslop/SKILL.md) | `unslop` | 清理模板化措辞和重复内容，保留原意、条款及数据 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/unslop/SKILL.md) |
| [通俗改写](skills/bro/SKILL.md) | `bro` | 把上一条答复换成简明易懂的表达 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/bro/SKILL.md) |

## 集成

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [Grok Bot 页面交接](skills/make-bot-ui/SKILL.md) | `make-bot-ui` | 为通过 Webhook 唤起 Grok Bot 的页面准备交接与本地设计 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/make-bot-ui/SKILL.md) |

## 流程

| 名称 | 标识 | 用途 | 来源 |
|---|---|---|---|
| [只读调查](skills/poteto-mode/playbooks/investigation.md) | `investigation` | 定位现状、来源、设计理由和证据边界 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/investigation.md) |
| [缺陷修复](skills/poteto-mode/playbooks/bug-fix.md) | `bug-fix` | 复现故障，排除竞争解释，修复后在同一入口复核 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/bug-fix.md) |
| [性能优化](skills/poteto-mode/playbooks/perf-issue.md) | `perf-issue` | 对固定负载建立基线并验证单次优化 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/perf-issue.md) |
| [迭代优化指标](skills/poteto-mode/playbooks/hillclimb.md) | `hillclimb` | 冻结测量方法，逐个假设验证并保留改进 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/hillclimb.md) |
| [运行时调查](skills/poteto-mode/playbooks/runtime-forensics.md) | `runtime-forensics` | 捕获正在发生的问题，定位机制与第一处异常 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) |
| [分析现有性能记录](skills/poteto-mode/playbooks/trace-forensics.md) | `trace-forensics` | 从文件和采样记录定位瓶颈与证据限制 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/trace-forensics.md) |
| [功能开发](skills/poteto-mode/playbooks/feature.md) | `feature` | 实现新行为，明确边界并验证使用结果 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/feature.md) |
| [保行为重构](skills/poteto-mode/playbooks/refactoring.md) | `refactoring` | 先固定可观察行为再改变内部结构 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/refactoring.md) |
| [小型原型](skills/poteto-mode/playbooks/prototype.md) | `prototype` | 通过低成本原型比较备选设计 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/prototype.md) |
| [视觉对照](skills/poteto-mode/playbooks/visual-parity.md) | `visual-parity` | 比较同条件下的两份界面，确认差异来源 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/visual-parity.md) |
| [编写技能](skills/poteto-mode/playbooks/authoring-a-skill.md) | `authoring-a-skill` | 编写或修改技能，检查引用、选择条件及示例 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) |
| [评估技能效果](skills/poteto-mode/playbooks/eval.md) | `eval` | 用隔离样例比较改动前后，按预定标准盲评 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/eval.md) |
| [跟进 PR](skills/poteto-mode/playbooks/babysit.md) | `babysit` | 按冲突、评审意见、持续集成顺序核实合入条件 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/babysit.md) |
| [核验并合入](skills/poteto-mode/playbooks/shipping.md) | `shipping` | 复查目标提交与合入顺序，仅执行明确授权的合并 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/shipping.md) |
| [长任务执行](skills/poteto-mode/playbooks/autonomous-run.md) | `autonomous-run` | 按可验证的阶段推进长任务，记录中断条件 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autonomous-run.md) |
| [独立 PR 交付](skills/poteto-mode/playbooks/autopilot-full.md) | `autopilot-full` | 协调多项独立改动的复核，并在获准后逐项合并 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-full.md) |
| [准备关联 PR](skills/poteto-mode/playbooks/autopilot-stack.md) | `autopilot-stack` | 按依赖顺序准备可审查的提交，不合入 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) |
| [接续工作](skills/poteto-mode/playbooks/session-pickup.md) | `session-pickup` | 还原已完成的工作、当前差异和下一步 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/session-pickup.md) |
| [安全暂停](skills/poteto-mode/playbooks/pause-safely.md) | `pause-safely` | 记录进度、未完成操作和恢复方式，保留现场 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/pause-safely.md) |
| [多阶段计划](skills/poteto-mode/playbooks/multi-phase-plan.md) | `multi-phase-plan` | 只制定里程碑、依赖与阶段验收方法 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) |
| [工作树清理](skills/poteto-mode/playbooks/worktree-cleanup.md) | `worktree-cleanup` | 盘点 Git 工作树、未提交变更和可回收空间 | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) |
| [创建 PR](skills/poteto-mode/playbooks/opening-a-pr.md) | `opening-a-pr` | 核对差异、提交与验证结果，准备或按授权创建 PR | [上游原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) |
