---
name: principle-boundary-discipline
description: "【通用】在配置、命令行及外部输入边界处理校验和错误。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 边界校验**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Boundary Discipline

Validate, narrow types, and handle errors where data crosses a system boundary (CLI args, config files, external APIs, network). Inside, trust the types: no re-validation and no redundant nil checks. Parse raw data into domain types at the boundary, and keep transport and framework types out of the public surface. Business logic lives in pure functions with no framework dependencies. The shell that calls them is thin.

Two tests. Is this data crossing a boundary right now? If not, the validation is redundant. Can this be a pure function the shell just calls? If yes, extract it.
