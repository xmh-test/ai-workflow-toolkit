---
name: principle-sequence-verifiable-units
description: "【通用】将复杂变更拆成可以分别复核的小步骤。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 按可验证单元推进**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Sequence work into verifiable units

Order work as small units that each end in a state you can check, and do not advance until the current one is green.

In a sweep, migration, or run of similar edits, each unit is a bracket: known-good state, one change, run the check, proceed. Run the per-unit check even when a tool does the edits.

Deliver in the order that proves the work: the failing test first, then the fix. The subtraction before the reshape. The baseline before the treatment. Each commit lands on its own.
