---
name: principle-model-the-domain
description: "【通用】状态与分支分散时，建立统一的领域数据结构。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 领域建模**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Model the Domain

Encode the domain in a data structure instead of scattering it across conditionals. The right structure makes invalid states unrepresentable and deletes branches.

Reach for a state machine instead of scattered booleans or phase checks, a typed model instead of loose parameters, a map, registry, or discriminated union instead of branching spread across files, a reducer instead of ad hoc mutations, and an index, queue, or normalized collection where the access pattern calls for it.

Do not force it. Keep boring code when the shape is clear, local, and unlikely to grow, and distrust an abstraction that adds indirection without removing branches or invalid states.

The sign that you skipped this: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first.
