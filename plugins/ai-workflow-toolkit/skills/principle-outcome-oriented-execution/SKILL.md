---
name: principle-outcome-oriented-execution
description: "【通用】分阶段迁移时对齐目标状态，避免短命的过渡代码。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 围绕目标推进**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Outcome-Oriented Execution

Optimize for the intended, verifiable end state rather than preserving smooth intermediate states.

**Why:** Keeping every intermediate step fully stable often creates temporary compatibility code that becomes long-lived debt. Converge on the target architecture and prove correctness at explicit verification boundaries.

**Core rule:**
- Prioritize end-state integrity over transitional stability
- Intermediate breakage is acceptable when it is planned, scoped, and reversible

**Guardrails:**
- Use this for planned rewrites and migrations with explicit phase boundaries
- Declare where temporary breakage is acceptable
- Keep high-signal checks for actively touched areas while migrating
- Require full static and runtime verification at plan completion
