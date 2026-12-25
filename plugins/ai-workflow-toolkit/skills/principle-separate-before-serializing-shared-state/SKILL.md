---
name: principle-separate-before-serializing-shared-state
description: "【通用】并发工作前先拆分共享写入目标，再决定是否串行。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 隔离共享状态**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Separate Before Serializing Shared State

When concurrent actors might write the same file, branch, key, or object, first ask whether they need one shared object or are publishing independent facts. Default to giving each actor its own file, key, branch, or state directory, and merge only where the state is read. Two workers writing their own field into one `state.json` is still shared mutation.

Only when one shared write target is a real invariant, serialize access structurally (a lockfile, a single writer, sequential phases, compare-and-swap). Instructions are not concurrency control, and "we need a lock" is a smell to check first.
