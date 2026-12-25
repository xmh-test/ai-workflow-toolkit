---
name: principle-explain-the-number
description: "【通用】发布数据前确认限制因素、测量对象和潜在干扰。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 解释测量结果**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Explain the Number

- **Write the decision before you run.** Name the result that would change it, and the noise floor. Stop when the run-to-run spread is larger than the effect.
- **Ask "why not double?"** Name the resource or code path that bounds the result, from a profile or counters taken during a run. A guess from reading the code is not a limiter.
- **List what else the number could be measuring** (errors, skipped or cached work, code that never ran, an untuned side, noise, a piece too small to matter) and rule out each one with evidence.
- **Keep the run count, the spread, and the limiter with the number.**

For a performance number, run the [benchmark-checklist](../benchmark-checklist/SKILL.md) skill. For an eval result, ask whether every run did the task, whether the gap holds across trials and models, and whether the scenario matters.
