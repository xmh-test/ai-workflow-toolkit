---
name: principle-attack-the-premise
description: "【通用】相同前提下连续修复失败时，单独验证该前提。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 质疑前提**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Attack the Premise

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes.

- Write the premise down: the one sentence every failed fix assumed.
- Test it before the next fix. Find an observation that would come out differently if the premise were false, and make it. Look at how the failures are distributed, not only at how large they are.
- If the evidence contradicts the premise, look for what the failures share that it did not predict. If one part always lands on the losing side, change what puts it there instead of adding a mechanism that cleans up after it.

Do not start the next fix before the premise is written down and tested.
