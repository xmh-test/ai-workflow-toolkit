---
name: principle-foundational-thinking
description: "【通用】选择核心数据结构，确认并发参与方究竟共享哪些状态。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 基础设计**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Foundational Thinking

Get the data shape right before writing logic. Define core types early, trace every access pattern, and choose structures that match the dominant paths. DRY the structure, not every line.

Before sharing state between actors, ask what happens if another actor modifies it concurrently. If the answer is not "nothing", isolate.

Scaffold first. Whatever helps every later phase (CI, tests, shared types) goes first, after removing dead code. Keep commits small and single-purpose.
