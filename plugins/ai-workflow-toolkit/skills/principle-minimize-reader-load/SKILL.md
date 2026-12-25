---
name: principle-minimize-reader-load
description: "【通用】让维护者少追踪隐式状态、层层转发与过长作用域。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 降低理解成本**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Minimize Reader Load

Reader load is the work a reader must do to understand code. It has two independent axes: layers to trace between the question and the answer, and hidden or mutable state to hold in their head. Guard both.

- Collapse layers that only forward: wrappers with one caller, adapters with no second implementation, pass-through methods. Inline them.
- Shrink state scope: returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync.
- Name an invariant once at the boundary, not in every consumer.

The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or cut state.
