---
name: principle-laziness-protocol
description: "【通用】控制修改规模，先判断能否删去多余代码或步骤。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 最小必要改动**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Laziness Protocol

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.
