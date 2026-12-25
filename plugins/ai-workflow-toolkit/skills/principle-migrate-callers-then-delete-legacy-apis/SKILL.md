---
name: principle-migrate-callers-then-delete-legacy-apis
description: "【通用】替换内部接口时，核验调用方迁移与旧接口退出条件。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 迁移调用方**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

仅在获得变更授权并确认旧接口不再承担外部兼容义务时执行移除。

# Migrate Callers Then Delete Legacy APIs

- Update tests to assert the new contract, and delete tests that only protect pre-refactor implementation details

**When this applies:**
- No external users depend on backward compatibility
- The project can absorb coordinated breaking changes
- The new API is part of a simplification or refactor initiative
