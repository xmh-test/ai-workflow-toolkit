# 工作流与工具清单

基于 [pstack 0.15.51](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack) · 60 个技能 · 22 个内置流程。链接按提交固定。

**通用** 无指定外部软件 · **按需** 只有特定步骤要工具 · **依赖** 完整结果需要工具或独立环境 · **平台** 外部平台专属，当前仅交接

使用 `$ai-workflow-toolkit:poteto-mode` 选择流程，或用 `$ai-workflow-toolkit:技能名` 指定单项。只有 setup-pstack 允许由模型隐式选用。其他入口沿用上游的显式调用约定，也可由已选工作模式按相对路径读取。

工具列讲的是使用条件。不得擅自安装依赖、扩大数据访问、启用云代理或执行外部写入。无法完成某项检查时指出缺口。

## 原则·核心

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [最小必要改动](skills/principle-laziness-protocol/SKILL.md) `principle-laziness-protocol` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-laziness-protocol/SKILL.md) |
| [基础设计](skills/principle-foundational-thinking/SKILL.md) `principle-foundational-thinking` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-foundational-thinking/SKILL.md) |
| [从第一性原理重新设计](skills/principle-redesign-from-first-principles/SKILL.md) `principle-redesign-from-first-principles` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-redesign-from-first-principles/SKILL.md) |
| [质疑前提](skills/principle-attack-the-premise/SKILL.md) `principle-attack-the-premise` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-attack-the-premise/SKILL.md) |
| [先精简再扩展](skills/principle-subtract-before-you-add/SKILL.md) `principle-subtract-before-you-add` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-subtract-before-you-add/SKILL.md) |
| [降低理解成本](skills/principle-minimize-reader-load/SKILL.md) `principle-minimize-reader-load` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-minimize-reader-load/SKILL.md) |
| [围绕目标推进](skills/principle-outcome-oriented-execution/SKILL.md) `principle-outcome-oriented-execution` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-outcome-oriented-execution/SKILL.md) |
| [体验优先](skills/principle-experience-first/SKILL.md) `principle-experience-first` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-experience-first/SKILL.md) |
| [比较备选设计](skills/principle-exhaust-the-design-space/SKILL.md) `principle-exhaust-the-design-space` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-exhaust-the-design-space/SKILL.md) |
| [构建复用工具](skills/principle-build-the-lever/SKILL.md) `principle-build-the-lever` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-build-the-lever/SKILL.md) |

## 原则·架构

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [领域建模](skills/principle-model-the-domain/SKILL.md) `principle-model-the-domain` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-model-the-domain/SKILL.md) |
| [边界校验](skills/principle-boundary-discipline/SKILL.md) `principle-boundary-discipline` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-boundary-discipline/SKILL.md) |
| [类型约束](skills/principle-type-system-discipline/SKILL.md) `principle-type-system-discipline` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-type-system-discipline/SKILL.md) |
| [操作幂等](skills/principle-make-operations-idempotent/SKILL.md) `principle-make-operations-idempotent` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-make-operations-idempotent/SKILL.md) |
| [迁移调用方](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) `principle-migrate-callers-then-delete-legacy-apis` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) |
| [隔离共享状态](skills/principle-separate-before-serializing-shared-state/SKILL.md) `principle-separate-before-serializing-shared-state` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) |

## 原则·验证

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [真实结果验证](skills/principle-prove-it-works/SKILL.md) `principle-prove-it-works` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-prove-it-works/SKILL.md) |
| [定位根因](skills/principle-fix-root-causes/SKILL.md) `principle-fix-root-causes` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-fix-root-causes/SKILL.md) |
| [按可验证单元推进](skills/principle-sequence-verifiable-units/SKILL.md) `principle-sequence-verifiable-units` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-sequence-verifiable-units/SKILL.md) |
| [验证可观察行为](skills/principle-test-behavior-not-implementation/SKILL.md) `principle-test-behavior-not-implementation` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) |
| [解释测量结果](skills/principle-explain-the-number/SKILL.md) `principle-explain-the-number` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-explain-the-number/SKILL.md) |

## 原则·协作

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [控制上下文](skills/principle-guard-the-context-window/SKILL.md) `principle-guard-the-context-window` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-guard-the-context-window/SKILL.md) |
| [减少无谓等待](skills/principle-never-block-on-the-human/SKILL.md) `principle-never-block-on-the-human` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-never-block-on-the-human/SKILL.md) |

## 原则·改进

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [把经验落实到机制](skills/principle-encode-lessons-in-structure/SKILL.md) `principle-encode-lessons-in-structure` | 通用 | 原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) |

## 调度

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [工作模式](skills/poteto-mode/SKILL.md) `poteto-mode` | 按需 | 只读分析无需软件。执行前按对应流程检查实际工具与权限 | Cursor Task、模型规则、cursor-team-kit 的 deslop、control-cli、control-ui，按流程选用 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/SKILL.md) |
| [技能导航](skills/poteto-help/SKILL.md) `poteto-help` | 通用 | 无外部软件要求 | 上游介绍 Cursor 命令及外部插件，本版查询随包目录 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-help/SKILL.md) |
| [能力配置](skills/setup-pstack/SKILL.md) `setup-pstack` | 按需 | 读取宿主可见能力或用户提供的配置。不会写全局模型规则 | Cursor 模型选择器与 .cursor/rules，Claude Code 使用另一套约定 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/setup-pstack/SKILL.md) |
| [设计新流程](skills/figure-it-out/SKILL.md) `figure-it-out` | 按需 | 按交付物选择验证工具，缺工具则标出未验证步骤 | 上游使用工作树、代理评审与决策日志 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/figure-it-out/SKILL.md) |

## 设计

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [架构比较](skills/architect/SKILL.md) `architect` | 通用 | 无需固定软件，争议方案可在允许时使用 arena | 上游争议设计会转交多模型评选 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/architect/SKILL.md) |
| [TypeScript 设计规范](skills/typescript-best-practices/SKILL.md) `typescript-best-practices` | 按需 | 阅读规则无需安装，验证需项目 TypeScript 编译器与配置 | 原版按 .ts 和 .tsx 路径匹配，本版显式选择 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/typescript-best-practices/SKILL.md) |
| [注释审查](skills/no-comments/SKILL.md) `no-comments` | 按需 | 源码足以静态审查，独立评委需要获准的只读代理 | 原版依赖 Comment Sicko 代理，当前适配为可复核的审查步骤 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-comments/SKILL.md) |

## 理解

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [解释实现](skills/how/SKILL.md) `how` | 按需 | 需要相关源码或可读片段，动态行为另需可复现实例 | 上游委派只读 Task，当前会话也可直接追踪 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/how/SKILL.md) |
| [追溯决策](skills/why/SKILL.md) `why` | 按需 | Git、PR 记录或用户提供的原始决策材料，缺少证据就标记未知 | 仓库历史与评审服务可按实际来源替换 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/why/SKILL.md) |
| [复述目标](skills/in-your-own-words/SKILL.md) `in-your-own-words` | 通用 | 无外部软件要求 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/in-your-own-words/SKILL.md) |
| [优化任务描述](skills/sharpen/SKILL.md) `sharpen` | 通用 | 只交付改写后的请求，不自动执行其内容 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/sharpen/SKILL.md) |
| [核实专业术语](skills/reframe/SKILL.md) `reframe` | 依赖 | 完整结果需要可访问的原始文献或网页检索。无法打开时省略未核实的引文 | 上游要求逐个打开来源链接 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reframe/SKILL.md) |
| [恢复工作上下文](skills/recall/SKILL.md) `recall` | 按需 | 当前会话、用户指定的记录或授权连接器。缺少历史就限定结论范围 | Cursor agent-transcripts、Git、gh、MCP 仅在相应来源存在时使用 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/recall/SKILL.md) |
| [讲解原理](skills/teach/SKILL.md) `teach` | 通用 | 文本即可。Mermaid 渲染及截图可选 | 上游以 how、why、unslop 组合讲解，支持图示 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/teach/SKILL.md) |

## 协作

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [多方案评选](skills/arena/SKILL.md) `arena` | 依赖 | 完整评选需相互隔离的候选、独立评审与相应授权。单会话方案比较须明确标识 | Cursor Task、多模型、Git worktree，异厂商评委适用于主观盲评 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/arena/SKILL.md) |
| [并行分工](skills/swarm/SKILL.md) `swarm` | 依赖 | 并发需可用且获准的多代理和隔离空间。串行只可作为明确标注的替代 | 原版使用 Cursor Cloud Agents、云分支及模型规则 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/swarm/SKILL.md) |
| [质疑式审查](skills/interrogate/SKILL.md) `interrogate` | 依赖 | 完整多模型评审需要独立模型和目标运行环境。缺少时仅做单方复核 | 上游 Task 评审组、独立工作树、项目测试命令 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/interrogate/SKILL.md) |

## 验证

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [变更影响分析](skills/blast-radius/SKILL.md) `blast-radius` | 按需 | 静态分析只需差异与源码，证明行为需项目运行环境 | 上游要求用运行中的代码验证关键假设 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/blast-radius/SKILL.md) |
| [基准测量复核](skills/benchmark-checklist/SKILL.md) `benchmark-checklist` | 按需 | 有记录即可审阅，重测按平台选择性能工具 | 示例 top、pidstat、运行时 profiler，非统一必装 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/benchmark-checklist/SKILL.md) |
| [先复现后修复](skills/tdd/SKILL.md) `tdd` | 依赖 | 需项目已有测试运行器或可执行复现。不能运行时列出替代验证与缺口 | 无指定测试框架 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/tdd/SKILL.md) |
| [建立项目验证技能](skills/create-verification-skill/SKILL.md) `create-verification-skill` | 依赖 | 要证明确实可用需目标应用、运行环境及界面、CLI 或接口驱动 | Cursor 技能路径和界面控制工具已改用宿主可用方式 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-verification-skill/SKILL.md) |
| [维护项目验证技能](skills/maintain-verification-skill/SKILL.md) `maintain-verification-skill` | 依赖 | 需已有验证技能、对应版本的应用及驱动。缺设备时仅报告静态差异 | 原版并行读源码并执行一次真实验证 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-verification-skill/SKILL.md) |
| [建立形式化验证](skills/create-formal-verification-skill/SKILL.md) `create-formal-verification-skill` | 依赖 | 按项目选模型检查器、证明助手或 SMT 工具，工具不可用时只交验证设计 | 工具由验证性质决定，可用 TLC、Lean、Z3 等 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-formal-verification-skill/SKILL.md) |
| [更新形式化验证](skills/maintain-formal-verification-skill/SKILL.md) `maintain-formal-verification-skill` | 依赖 | 需已有验证资产与原验证器，可用历史差异或基线快照 | 视项目约定使用 Git 及特定版本的形式化工具 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-formal-verification-skill/SKILL.md) |
| [验证并绘制状态图](skills/statechart/SKILL.md) `statechart` | 依赖 | Node 22.18 至 22.x 或 23.6+、Bun 1.1.5+、Deno 2+ 三选一。TLA+ 用 Java 11+ 与 TLC，设置 TLA2TOOLS 指向本地 JAR 或经 mise 联网安装。Lean 路径需 Lean 4.34.1 和 Lake | 原版 SVG 输出使用 pele@1.9.0。缺渲染器可交 Mermaid 源码。原生 Windows 用 Node | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/SKILL.md) |

## 改进

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [复盘经验](skills/reflect/SKILL.md) `reflect` | 通用 | 当前会话即可。编辑已有技能需可写源码和相应授权 | 上游使用 Cursor 技能路径，本版只定位用户维护的源码 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reflect/SKILL.md) |
| [防止重复错误](skills/correct/SKILL.md) `correct` | 按需 | 用历史或给定反例定位，落实到项目时需其测试、类型或检查工具 | 可选 Git 历史、评审记录、CI，未授权不改写或提交 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/correct/SKILL.md) |
| [精简技能规则](skills/no-prose/SKILL.md) `no-prose` | 按需 | 清点只需文本。删除前需针对性验证，盲评需隔离会话 | 上游多模型盲评使用 arena，本版按评估条件披露缺口 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-prose/SKILL.md) |
| [提炼个人工作方式](skills/automate-me/SKILL.md) `automate-me` | 按需 | 用户给出的示例、当前会话或指定记录即可。只在指定范围使用历史 | 原版用 Cursor agent-transcripts、create-skill、多代理。无需扫描账户目录 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/automate-me/SKILL.md) |

## 沟通

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [记录决策依据](skills/show-me-your-work/SKILL.md) `show-me-your-work` | 按需 | 随包 log.sh 需 Bash、date、tr 等常用命令。无 Bash 可使用 TSV 模板 | 上游可关联 Git 工作树和 PR。记录可公开结论，不采集私密思考 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/show-me-your-work/SKILL.md) |
| [同步当前进度](skills/ketchup/SKILL.md) `ketchup` | 通用 | 当前会话即可。图形展示按宿主支持选择 | 可选 Mermaid、已有图像或外部 visualize 工具 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup/SKILL.md) |
| [生成进展短片](skills/ketchup-video/SKILL.md) `ketchup-video` | 依赖 | 需可用的本地视频渲染及抽帧能力，例如 FFmpeg。缺少时交文字进度和待定项 | 上游不限定具体编码器，需可检查成片 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup-video/SKILL.md) |
| [技术写作](skills/technical-writing/SKILL.md) `technical-writing` | 通用 | 无固定工具，沿用用户指定语言、格式和仓库约定 | 英文文体细则只用于英文材料 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/technical-writing/SKILL.md) |
| [精简文字](skills/unslop/SKILL.md) `unslop` | 通用 | 无外部软件要求 | 英文写作样例按目标语言取舍 | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/unslop/SKILL.md) |
| [通俗改写](skills/bro/SKILL.md) `bro` | 通用 | 无外部软件要求 | — | [原文](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/bro/SKILL.md) |

## 集成

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [Grok Bot 页面交接](skills/make-bot-ui/SKILL.md) `make-bot-ui` | 平台 | 真实接入需 Cursor Routines、Grok Bot、密钥交接及服务端。Codex 仅准备方案和模拟验证 | 原生 update_state、secret-request、服务端运行环境与可选 Tailscale。此包不提供连接或部署 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/make-bot-ui/SKILL.md) |

## 流程

| 名称 | 标记 | 本版条件 | 上游工具或适配差异 | 追溯 |
|---|---|---|---|---|
| [只读调查](skills/poteto-mode/playbooks/investigation.md) `investigation` | 通用 | 资料或快照即可 | 原版调用 why 与 unslop | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/investigation.md) |
| [缺陷修复](skills/poteto-mode/playbooks/bug-fix.md) `bug-fix` | 按需 | 运行时证据需应用或可执行复现 | 原版含 cursor-team-kit、Task、可选 Cursor Loop 和 PR 步骤 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/bug-fix.md) |
| [性能优化](skills/poteto-mode/playbooks/perf-issue.md) `perf-issue` | 依赖 | 实际运行器及 profiler，按平台选择 | 上游使用控制技能、性能分析工具和可选 SQLite | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/perf-issue.md) |
| [迭代优化指标](skills/poteto-mode/playbooks/hillclimb.md) `hillclimb` | 依赖 | 可重复测量脚本，隔离环境和停止阈值 | 上游使用 worktree 与逐次提交 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/hillclimb.md) |
| [运行时调查](skills/poteto-mode/playbooks/runtime-forensics.md) `runtime-forensics` | 依赖 | 需获准使用目标进程的采样工具，按平台选择 | 如 CDP、性能记录、堆快照等 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) |
| [分析现有性能记录](skills/poteto-mode/playbooks/trace-forensics.md) `trace-forensics` | 按需 | 需要原始记录和对应格式的解析器 | 如 Node、SQLite、Perfetto 或平台专用工具 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/trace-forensics.md) |
| [功能开发](skills/poteto-mode/playbooks/feature.md) `feature` | 按需 | 项目构建、测试或交互入口按目标选择 | 上游使用 Task、UI 控制和 PR 流程 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/feature.md) |
| [保行为重构](skills/poteto-mode/playbooks/refactoring.md) `refactoring` | 按需 | 需可比较的前后证据，运行依赖由项目决定 | 上游使用 Task 与代码审查 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/refactoring.md) |
| [小型原型](skills/poteto-mode/playbooks/prototype.md) `prototype` | 按需 | 可按场景选择浏览器、渲染器或脚本 | 上游可使用 control-ui | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/prototype.md) |
| [视觉对照](skills/poteto-mode/playbooks/visual-parity.md) `visual-parity` | 依赖 | 匹配的截图或捕获能力，必要时使用图像差异工具 | 上游要求在目标界面反复复核 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/visual-parity.md) |
| [编写技能](skills/poteto-mode/playbooks/authoring-a-skill.md) `authoring-a-skill` | 通用 | 可用内置技能创建器，缺少时直接按规范检查 | Cursor create-skill 在 Codex 可对应 skill-creator | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) |
| [评估技能效果](skills/poteto-mode/playbooks/eval.md) `eval` | 按需 | 机械项用可复跑的检查。主观盲评需匿名产物、独立会话与评委 | 上游使用 arena、不同厂商的模型和受限的工作区记录 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/eval.md) |
| [跟进 PR](skills/poteto-mode/playbooks/babysit.md) `babysit` | 依赖 | 需可读取 PR 与 CI 的授权连接器、gh 或 Origin CLI | 上游 watch-pr 需 Bun、commander，Bugbot 可选，Graphite 非必需 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/babysit.md) |
| [核验并合入](skills/poteto-mode/playbooks/shipping.md) `shipping` | 依赖 | 需 Git 与能查询及合并目标 PR 的服务、相应权限 | 原版使用 gh 或 Origin、云验证，Graphite 可选 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/shipping.md) |
| [长任务执行](skills/poteto-mode/playbooks/autonomous-run.md) `autonomous-run` | 按需 | 当前会话可分阶段执行。无人值守依赖真实调度能力 | Cursor Loop 为上游选项，无后台能力时不承诺继续 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autonomous-run.md) |
| [独立 PR 交付](skills/poteto-mode/playbooks/autopilot-full.md) `autopilot-full` | 依赖 | 需 Git、PR 服务、CI 与对应权限。并行需隔离代理 | 上游云代理、gh 或 Origin、control-ui 或 control-cli，Graphite 可选 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-full.md) |
| [准备关联 PR](skills/poteto-mode/playbooks/autopilot-stack.md) `autopilot-stack` | 依赖 | 本地准备需 Git，创建远端 PR 需有权限的服务 | 上游沿用 autopilot-full 的工具链，需区分工作树与分支 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) |
| [接续工作](skills/poteto-mode/playbooks/session-pickup.md) `session-pickup` | 按需 | 用户提供的交接记录与当前现场，缺少历史可从快照继续 | Cursor 会话和云代理记录须有可读取的授权来源 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/session-pickup.md) |
| [安全暂停](skills/poteto-mode/playbooks/pause-safely.md) `pause-safely` | 通用 | 文本交接即可，进程处理限于本次启动的任务 | 按需使用宿主任务管理能力 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/pause-safely.md) |
| [多阶段计划](skills/poteto-mode/playbooks/multi-phase-plan.md) `multi-phase-plan` | 通用 | 无外部软件要求 | 关联 PR 和工期按实际需要选择 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) |
| [工作树清理](skills/poteto-mode/playbooks/worktree-cleanup.md) `worktree-cleanup` | 依赖 | Git 必需，模拟器盘点另需 macOS、Xcode 与 simctl | 原版审计还用 Bash、jq、gh 或 Origin 及 Cursor 历史，本版不调用其历史扫描脚本 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) |
| [创建 PR](skills/poteto-mode/playbooks/opening-a-pr.md) `opening-a-pr` | 依赖 | 远端操作需 Git 加托管平台、认证和写权限 | 原版使用 gh、Origin 或 Cursor PR 能力 | [适配](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) |

## 外部组件与未注册的自动化

- **Benny · setup-benny**　需 Cursor Automations、Cursor 项目配置、Slack 连接和目标仓库。只在上游存档中
- **Benny · triage-issue-reports**　需 Cursor 自动化、Slack 消息和缺陷分派权限。只在上游存档中
- **Benny · reproduce-and-fix-issues**　需 Cursor 自动化、可复现目标应用、界面控制、仓库和消息权限。只在上游存档中
- **poteto-agent、comment-sicko**　Cursor 自定义代理配置，保留在原始快照。当前宿主可获准使用独立代理时按职责分工
- **cursor-team-kit**　独立插件。上游引用 deslop、control-ui 和 control-cli。使用宿主已有的等效工具并核实真实结果
- **watch-pr**　原工具使用 Bun、commander、gh 及相应授权。本版按服务直接核对，不自动安装 Bun 包
- **worktree-audit.sh**　原工具依赖 Git、Bash、jq 和部分 Cursor 本地目录。本版按指定项目只读列出状态
- **模型与会话**　原版的厂商模型、代理名称、快捷键、历史目录和 Loop 不随插件安装。可用模型、并发、联网、权限均由宿主决定

原文表示保留上游正文及本地入口提示。适配表示使用本地维护的等价流程或平台交接说明。链接均指向上游对应原始文件。
