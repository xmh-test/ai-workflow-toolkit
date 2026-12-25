---
name: principle-guard-the-context-window
description: "【通用】处理长文件和多阶段任务时划分范围，保留关键信息。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 控制上下文**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

长任务先分段、限定范围并总结阶段证据，只有宿主支持并已获授权时才委派。

# Guard the Context Window

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress.

**Pattern:**
- **Size phases and cap scope.** Limit files per phase, set turn budgets, account for mechanism costs.
