---
name: principle-fix-root-causes
description: "【通用】从现象向前追踪第一处偏差，查证形成错误的机制。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 定位根因**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Fix Root Causes

Fix the fault, not the place where it surfaced. The root cause is the first place the system did something it should not do, or failed to handle a state it should handle.

- Reproduce first. Ask "why" until the answer is a wrong decision in the code. When stuck, instrument and read the actual state.
- Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check there hides the bug, so find what produced it. Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug.
- Fix the pattern, not the instance. Find every place with the same fault.
- If the deciding fact took a deep dig, propose the cheap, always-on signal that would have shown it at first look.
