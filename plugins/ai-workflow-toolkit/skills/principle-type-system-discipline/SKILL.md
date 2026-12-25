---
name: principle-type-system-discipline
description: "【通用】设计接口和类型时限制非法状态，覆盖全部合法分支。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 类型约束**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Type System Discipline

Make the compiler reject impossible states, mismatched primitives, and unhandled variants.

- **Brand semantic primitives.** If two arguments share a primitive type but mean different things, give each its own type. Validate once at creation.
- **External data is untyped until parsed.** JSON, RPC payloads, CLI args, config, environment variables, and database rows go through a parse function at the boundary that returns the typed model.
- **Derive types from authoritative schemas.** When a schema file owns a shape, derive the type from it instead of hand-rolling a parallel one.

For TypeScript syntax, see the **typescript-best-practices** skill.
