---
name: principle-prove-it-works
description: "【通用】交付前核验真实产物、执行路径、数据值或实际差异。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 真实结果验证**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Prove It Works

Verify every output by checking the real thing directly: run the feature, read the actual value, inspect the diff. Proxies (file mtimes, self-reports, cached output, "it compiles") do not count. When a check fails, suspect the observation method before the system.

Script the check when you can. A deterministic script that reruns the comparison beats a one-time look. Keep its output where the human can see it, and commit it only when the trail must be auditable later.
