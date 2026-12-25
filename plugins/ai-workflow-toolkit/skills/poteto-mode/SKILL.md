---
name: poteto-mode
description: "【按需】按任务选择原则、专项技能与流程，核实交付证据。只读分析无需软件。执行前按对应流程检查实际工具与权限"
---

**按需 · 工作模式**　只读分析无需软件。执行前按对应流程检查实际工具与权限

# 选择任务流程

1. 明确用户想拿到的结果、允许改动的范围和可以核验的完成条件。只读问题保持只读。按任务选下面一个主流程，打开对应文件。小问题可直接选择一项技能，缺少匹配流程时读 [设计新流程](../figure-it-out/SKILL.md)。
2. 阅读与当前选择有关的原则全文。选择会改变结果的少数原则，无需逐项复述。跨模块设计用 [architect](../architect/SKILL.md)，测量结果用 [benchmark-checklist](../benchmark-checklist/SKILL.md)，审查用 [interrogate](../interrogate/SKILL.md)，复盘用 [reflect](../reflect/SKILL.md)。
3. 在当前授权内执行。按本地仓库约定选择工具。只有宿主支持且任务已获授权时才使用多代理或外部服务。分工前隔离写入位置，并在汇总时独立读取结果。不要因工作流而扩大推送、合并、发布、删除或发送权限。
4. 在真实交付物上复核完成条件。对读写差异、原始结果和未验证项分别给证据。需要交接时按 [决策记录](../show-me-your-work/SKILL.md) 记录可复查的结论。输出使用用户的语言。
5. 写作、分析与非开发任务同样适用。核查引用、数字和交付文件，跳过无关的代码、PR 与代理步骤。按需查阅[完整能力和工具清单](../../TOOLS.md)。

## 可选流程

- [只读调查](playbooks/investigation.md) · 定位现状、来源、设计理由和证据边界
- [缺陷修复](playbooks/bug-fix.md) · 复现故障，排除竞争解释，修复后在同一入口复核
- [性能优化](playbooks/perf-issue.md) · 对固定负载建立基线并验证单次优化
- [迭代优化指标](playbooks/hillclimb.md) · 冻结测量方法，逐个假设验证并保留改进
- [运行时调查](playbooks/runtime-forensics.md) · 捕获正在发生的问题，定位机制与第一处异常
- [分析现有性能记录](playbooks/trace-forensics.md) · 从文件和采样记录定位瓶颈与证据限制
- [功能开发](playbooks/feature.md) · 实现新行为，明确边界并验证使用结果
- [保行为重构](playbooks/refactoring.md) · 先固定可观察行为再改变内部结构
- [小型原型](playbooks/prototype.md) · 通过低成本原型比较备选设计
- [视觉对照](playbooks/visual-parity.md) · 比较同条件下的两份界面，确认差异来源
- [编写技能](playbooks/authoring-a-skill.md) · 编写或修改技能，检查引用、选择条件及示例
- [评估技能效果](playbooks/eval.md) · 用隔离样例比较改动前后，按预定标准盲评
- [跟进 PR](playbooks/babysit.md) · 按冲突、评审意见、持续集成顺序核实合入条件
- [核验并合入](playbooks/shipping.md) · 复查目标提交与合入顺序，仅执行明确授权的合并
- [长任务执行](playbooks/autonomous-run.md) · 按可验证的阶段推进长任务，记录中断条件
- [独立 PR 交付](playbooks/autopilot-full.md) · 协调多项独立改动的复核，并在获准后逐项合并
- [准备关联 PR](playbooks/autopilot-stack.md) · 按依赖顺序准备可审查的提交，不合入
- [接续工作](playbooks/session-pickup.md) · 还原已完成的工作、当前差异和下一步
- [安全暂停](playbooks/pause-safely.md) · 记录进度、未完成操作和恢复方式，保留现场
- [多阶段计划](playbooks/multi-phase-plan.md) · 只制定里程碑、依赖与阶段验收方法
- [工作树清理](playbooks/worktree-cleanup.md) · 盘点 Git 工作树、未提交变更和可回收空间
- [创建 PR](playbooks/opening-a-pr.md) · 核对差异、提交与验证结果，准备或按授权创建 PR

## 原则索引

- [最小必要改动](../principle-laziness-protocol/SKILL.md) · 控制修改规模，先判断能否删去多余代码或步骤
- [基础设计](../principle-foundational-thinking/SKILL.md) · 选择核心数据结构，确认并发参与方究竟共享哪些状态
- [从第一性原理重新设计](../principle-redesign-from-first-principles/SKILL.md) · 需求改变时检查旧前提是否仍成立，比较从头设计的结构
- [质疑前提](../principle-attack-the-premise/SKILL.md) · 相同前提下连续修复失败时，单独验证该前提
- [先精简再扩展](../principle-subtract-before-you-add/SKILL.md) · 扩展功能前先识别冗余校验、无用引用和重复实现
- [降低理解成本](../principle-minimize-reader-load/SKILL.md) · 让维护者少追踪隐式状态、层层转发与过长作用域
- [围绕目标推进](../principle-outcome-oriented-execution/SKILL.md) · 分阶段迁移时对齐目标状态，避免短命的过渡代码
- [体验优先](../principle-experience-first/SKILL.md) · 产品范围或交互存在取舍时，优先保障用户的完整体验
- [比较备选设计](../principle-exhaust-the-design-space/SKILL.md) · 面对未知设计，制作少量可比较的原型再决定
- [构建复用工具](../principle-build-the-lever/SKILL.md) · 把重复手工操作和验证转成可复跑的方法或工具
- [领域建模](../principle-model-the-domain/SKILL.md) · 状态与分支分散时，建立统一的领域数据结构
- [边界校验](../principle-boundary-discipline/SKILL.md) · 在配置、命令行及外部输入边界处理校验和错误
- [类型约束](../principle-type-system-discipline/SKILL.md) · 设计接口和类型时限制非法状态，覆盖全部合法分支
- [操作幂等](../principle-make-operations-idempotent/SKILL.md) · 设计重试和生命周期操作，让中断重跑收敛到同一结果
- [迁移调用方](../principle-migrate-callers-then-delete-legacy-apis/SKILL.md) · 替换内部接口时，核验调用方迁移与旧接口退出条件
- [隔离共享状态](../principle-separate-before-serializing-shared-state/SKILL.md) · 并发工作前先拆分共享写入目标，再决定是否串行
- [真实结果验证](../principle-prove-it-works/SKILL.md) · 交付前核验真实产物、执行路径、数据值或实际差异
- [定位根因](../principle-fix-root-causes/SKILL.md) · 从现象向前追踪第一处偏差，查证形成错误的机制
- [按可验证单元推进](../principle-sequence-verifiable-units/SKILL.md) · 将复杂变更拆成可以分别复核的小步骤
- [验证可观察行为](../principle-test-behavior-not-implementation/SKILL.md) · 选用外部可观察结果，让内部重构不破坏正确的测试
- [解释测量结果](../principle-explain-the-number/SKILL.md) · 发布数据前确认限制因素、测量对象和潜在干扰
- [控制上下文](../principle-guard-the-context-window/SKILL.md) · 处理长文件和多阶段任务时划分范围，保留关键信息
- [减少无谓等待](../principle-never-block-on-the-human/SKILL.md) · 在既有授权内自主推进可逆工作，识别不可逆操作
- [把经验落实到机制](../principle-encode-lessons-in-structure/SKILL.md) · 将反复遇到的问题转成数据约束、检查或回归测试
