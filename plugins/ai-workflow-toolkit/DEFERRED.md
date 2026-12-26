# 暂未纳入的技能与流程

按 Lauren Tan 的 [pstack 0.15.51](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md) 盘点。点击名称可查看该版本的上游原文。已纳入的条目见[选用清单](UPSTREAM.md)。

| 类型 | 上游总数 | 已纳入 | 暂未纳入 |
|---|---:|---:|---:|
| 功能技能 | 36 | 4 | 32 |
| 原则技能 | 24 | 7 | 17 |
| 内置流程 | 22 | 1 | 21 |

以下 49 个技能只作记录，不会出现在本地技能菜单中。最后一节的 21 个流程单独统计。使用条件和取舍是本地评估，未纳入的内容没有随插件安装。

## 功能技能（32 个）

### 需求澄清与提示词（3 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [in-your-own-words](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/in-your-own-words/SKILL.md) | 开工前用自己的话复述目标、问题和期望结果，供用户确认理解。 | 需要开工前单独确认理解时可直接用，简单任务可略过。 |
| [sharpen](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/sharpen/SKILL.md) | 改写提示词，补足专业方法、原始材料和独立验收方式。 | 适合先打磨提示词再交给其他人执行。原文可独立使用。 |
| [reframe](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reframe/SKILL.md) | 找出用户描述对应的专业概念，借鉴其他领域的方案重新表述问题。 | 需要跨领域检索并逐一核实来源，适合概念探索。 |

### AI 复盘与技能改进（1 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [automate-me](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/automate-me/SKILL.md) | 依据个人历史工作习惯，起草自己的工作模式技能。 | 需要获准的历史样本，并需替换 Cursor 会话路径和技能创建命令。 |

### 代码审查与回归风险（3 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [interrogate](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/interrogate/SKILL.md) | 让不同模型质疑同一份代码改动，保留运行能证实的问题。 | 需要可执行的验证、独立评审环境及多模型调度，适合代码审查插件。 |
| [blast-radius](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/blast-radius/SKILL.md) | 追查改动范围之外可能受影响的地方，运行代码验证关键安全前提。 | 需要可运行的项目和变更基线，适合合并前的回归分析。 |
| [no-comments](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-comments/SKILL.md) | 让独立审查者识别冗余注释，并建议如何用代码表达其中的约束。 | 原版调用独立的 Comment Sicko 代理，需另接审查能力。 |

### 测试与效果验证（4 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [tdd](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/tdd/SKILL.md) | 先写能复现缺陷的失败测试，再修复并复跑。 | 需要可复现问题及能快速运行的测试，适合项目开发流程。 |
| [create-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-verification-skill/SKILL.md) | 为项目生成可脚本化操作真实应用的验证技能和功能清单。 | 需要应用驱动、真实运行入口和项目技能目录，适合测试工具箱。 |
| [maintain-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-verification-skill/SKILL.md) | 对照源码和实际运行结果，更新项目验证技能和功能清单。 | 已有应用验证技能、功能清单和可复跑环境时再考虑。 |
| [benchmark-checklist](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/benchmark-checklist/SKILL.md) | 审查性能测试的瓶颈、误差、重复性和端到端影响。 | 需要采样、性能剖析和重复测量数据。 |

### 形式化验证（3 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [create-formal-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-formal-verification-skill/SKILL.md) | 选取难靠常规测试覆盖的性质，验证后生成可反复运行的检查技能。 | 先确定待证明的性质，再按需选 TLC、Lean 或 Z3 等工具。 |
| [maintain-formal-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-formal-verification-skill/SKILL.md) | 代码变化后同步验证模型和断言，区分验证方法失效与产品缺陷。 | 需要已有的模型、断言及匹配的验证工具链。 |
| [statechart](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/SKILL.md) | 把 TLA+ 模型或 Lean 4 证明画成图，标出反例路径或证明缺口。 | 适用于 TLA+ 或 Lean 项目，需要相应验证器和绘图工具。 |

### 代码理解与设计（5 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [how](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/how/SKILL.md) | 沿实现路径说明当前系统如何工作。 | 依赖项目源码，上游以只读代理追踪实现。 |
| [why](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/why/SKILL.md) | 从提交、PR 讨论等历史记录追溯当初的设计理由。 | 有可追溯的提交历史、PR 讨论或决策记录时再使用。 |
| [teach](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/teach/SKILL.md) | 结合实现和设计理由，用通俗讲解和图示帮助读者理解。 | 组合 how、why 等技能，适合代码教学。 |
| [architect](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/architect/SKILL.md) | 编码前先明确调用方式、核心类型、模块边界与接口。 | 适合接口与模块设计，上游在方案有争议时会调用 arena。 |
| [typescript-best-practices](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/typescript-best-practices/SKILL.md) | 在 TypeScript 和 TSX 中落实类型设计和代码实践。 | 仅面向 TypeScript 和 TSX 项目。 |

### 工作流与配置（3 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [poteto-help](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-help/SKILL.md) | 按目标介绍适用技能、原则或流程，并给出调用示例。 | 原版面向全量目录和 Cursor 命令，当前四个入口已有使用说明。 |
| [figure-it-out](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/figure-it-out/SKILL.md) | 现有流程无法覆盖任务时，为本次任务设计可复查的执行步骤。 | 适合需独立设计流程、实验和决策记录的复杂项目。 |
| [setup-pstack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/setup-pstack/SKILL.md) | 检测可用模型，为不同工作角色配置模型与推理预算。 | 写入 Cursor 的角色与模型配置，当前插件不接管模型选择。 |

### 多代理协作（2 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [arena](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/arena/SKILL.md) | 让多个代理独立完成同一任务，比较结果并合并各方案的优点。 | 需要相互隔离的候选环境，主观评选还需独立评审。 |
| [swarm](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/swarm/SKILL.md) | 将任务分片、并行检查或竞赛，汇总各代理结果。 | 依赖可用的并行代理和隔离工作区，原版使用 Cursor 云代理。 |

### 进度与交接（4 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [recall](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/recall/SKILL.md) | 从多次会话和共享记录中恢复某个主题的近期进展。 | 需要用户授权的跨会话记录，并需替换 Cursor 历史目录。 |
| [ketchup](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup/SKILL.md) | 汇总本次会话自上条用户消息以来的进展和待决定事项。 | 适合在长会话中多次查看进展和待决事项。 |
| [ketchup-video](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup-video/SKILL.md) | 把本轮进展做成带字幕的短视频，另列待决定事项。 | 需先取得进展材料，并能渲染、检查视频。 |
| [show-me-your-work](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/show-me-your-work/SKILL.md) | 把重要决策、依据、证据和结果记入可供事后复查的表格。 | 适合需要留存可供复核的 TSV 决策记录的长任务。 |

### 写作与表达（3 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [technical-writing](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/technical-writing/SKILL.md) | 按读者需求编写技术文档、提案、README、PR 说明和提交信息。 | 具体文体和格式交给项目写作规范，英文规则需按语言取舍。 |
| [unslop](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/unslop/SKILL.md) | 去掉写作中的模板化表达和冗余措辞。 | 原文含大量英文词句和标点限制，适合专门的文风审校。 |
| [bro](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/bro/SKILL.md) | 用通俗直接的语言重述上一条答复。 | 需要单独的通俗解释入口时可直接用。 |

### 外部集成（1 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [make-bot-ui](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/make-bot-ui/SKILL.md) | 创建能通过 Webhook 触发 Grok Bot 的操作页面或仪表盘。 | 依赖 Grok Bot、Webhook、服务端密钥和平台接入能力。 |

## 原则技能（17 个）

这些原则通常在特定工程或验证场景下使用。插件当前使用的 7 条工作原则不在本节重复列出。

### 核心原则（9 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [principle-laziness-protocol](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-laziness-protocol/SKILL.md) | 优先删除多余内容，用能解决问题的最小改动完成任务。 | 适合控制重构规模，当前入口已覆盖最小必要改动。 |
| [principle-foundational-thinking](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-foundational-thinking/SKILL.md) | 先确定核心数据结构及共享状态，再写处理逻辑。 | 适合数据结构设计与并发状态规划。 |
| [principle-redesign-from-first-principles](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-redesign-from-first-principles/SKILL.md) | 把新需求当作最初就存在的条件，重新审视整体设计。 | 适合重新评估整体设计，常规增量修改无需扩大范围。 |
| [principle-subtract-before-you-add](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-subtract-before-you-add/SKILL.md) | 新增内容前先清掉无用逻辑和重复检查。 | 适合重构或清理冗余，规则精简已有 no-prose。 |
| [principle-minimize-reader-load](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-minimize-reader-load/SKILL.md) | 减少读者需要穿过的层级和必须记住的隐藏状态。 | 适合审查调用层级、包装函数与可变状态。 |
| [principle-outcome-oriented-execution](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-outcome-oriented-execution/SKILL.md) | 分阶段改造时围绕最终目标推进，减少用完即弃的过渡方案。 | 适合有明确验证边界、允许短暂中间故障的迁移。 |
| [principle-experience-first](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-experience-first/SKILL.md) | 优先满足用户的实际体验，把关键功能做扎实。 | 适合权衡产品体验和开发成本。 |
| [principle-exhaust-the-design-space](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-exhaust-the-design-space/SKILL.md) | 设计缺少依据时，用两三个候选原型进行对比。 | 适合需要做多个原型对比的交互或架构决策。 |
| [principle-build-the-lever](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-build-the-lever/SKILL.md) | 把非简单工作做成可复跑的脚本、生成器或检查工具。 | 原版倾向为非简单任务留下工具文件，按需自动化更适合当前范围。 |

### 架构原则（6 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [principle-model-the-domain](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-model-the-domain/SKILL.md) | 用结构表达领域规则，避免规则散落在多个条件分支里。 | 适合业务建模与复杂状态表达。 |
| [principle-boundary-discipline](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-boundary-discipline/SKILL.md) | 在系统边界集中做输入校验，简化内部业务逻辑。 | 适合设计 API、配置和输入校验边界。 |
| [principle-type-system-discipline](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-type-system-discipline/SKILL.md) | 用类型约束合法状态，尽早排除非法组合。 | 适合具备相应类型系统的项目。 |
| [principle-make-operations-idempotent](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-make-operations-idempotent/SKILL.md) | 让部分执行后的重试也能达到相同最终状态。 | 适合可重试写入、批处理及中断恢复。 |
| [principle-migrate-callers-then-delete-legacy-apis](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | 迁移调用方后清理旧接口，减少长期兼容层。 | 移除旧接口前要确认外部兼容承诺和迁移授权。 |
| [principle-separate-before-serializing-shared-state](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) | 先尝试隔离共享状态，确需共享再安排顺序写入。 | 适合并发写入、共享资源和同步策略设计。 |

### 验证原则（2 个）

| 上游技能 | 用途 | 暂缓原因或适用条件 |
|---|---|---|
| [principle-test-behavior-not-implementation](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) | 断言用户能观察到的行为，让内部重构不影响测试。 | 适合测试设计和测试用例审查，可由专用测试插件引用。 |
| [principle-explain-the-number](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-explain-the-number/SKILL.md) | 确认数字实际测到了什么，找出瓶颈并排除测量干扰。 | 适合性能与评估数据核验，原版在性能任务中引用 benchmark-checklist。 |

## 内置流程（21 个）

上游将这些步骤放在 `poteto-mode/playbooks/` 下。当前只保留了 `eval`，通过 `no-prose` 使用。下列流程没有独立技能入口。

| 分类 | 上游流程 | 用途 |
|---|---|---|
| 调查与修复 | [investigation](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/investigation.md) | 只读调查系统行为和设计依据 |
| 调查与修复 | [bug-fix](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/bug-fix.md) | 复现缺陷、追查根因、修复并复验 |
| 调查与修复 | [perf-issue](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/perf-issue.md) | 对照基线定位并优化性能瓶颈 |
| 调查与修复 | [hillclimb](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/hillclimb.md) | 围绕单一指标反复试验和测量 |
| 调查与修复 | [runtime-forensics](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) | 采集运行时证据定位异常 |
| 调查与修复 | [trace-forensics](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/trace-forensics.md) | 分析采集到的性能记录与快照 |
| 设计与开发 | [feature](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/feature.md) | 开发或修改功能 |
| 设计与开发 | [refactoring](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/refactoring.md) | 重构实现并保持外部行为 |
| 设计与开发 | [prototype](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/prototype.md) | 用低成本原型验证设计选择 |
| 设计与开发 | [visual-parity](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/visual-parity.md) | 逐像素比较两个界面的视觉效果 |
| 技能编写与评估 | [authoring-a-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) | 编写或修改 SKILL.md |
| 交付与合并 | [opening-a-pr](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) | 组织提交并创建 PR |
| 交付与合并 | [babysit](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/babysit.md) | 处理 PR 冲突、评审和持续集成，推进到可合并 |
| 交付与合并 | [shipping](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/shipping.md) | 独立验证并按顺序合并已通过的变更 |
| 交付与合并 | [autopilot-full](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-full.md) | 自动推进多个 PR，直至合并 |
| 交付与合并 | [autopilot-stack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) | 准备并验证多个 PR，留给人评审和合并 |
| 长任务与工作区管理 | [multi-phase-plan](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) | 制定分阶段计划 |
| 长任务与工作区管理 | [autonomous-run](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autonomous-run.md) | 持续执行长任务，直到达到完成条件 |
| 长任务与工作区管理 | [session-pickup](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/session-pickup.md) | 接续之前会话中尚未完成的任务 |
| 长任务与工作区管理 | [pause-safely](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/pause-safely.md) | 安全暂停，保留恢复所需的信息 |
| 长任务与工作区管理 | [worktree-cleanup](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) | 清理废弃工作树和过期模拟器 |

本页是固定版本的目录快照。上游新增文件不会自动安装。调整选用范围时请同步更新本页和[来源与维护](UPSTREAM.md)。
