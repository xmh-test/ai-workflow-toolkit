---
name: principle-redesign-from-first-principles
description: "【通用】需求改变时检查旧前提是否仍成立，比较从头设计的结构。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 从第一性原理重新设计**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Redesign From First Principles

When integrating a change, don't bolt it onto the existing design. Redesign as if the requirement had been a foundational assumption from the start.

- Read all affected files and understand the current design
- Ask: "if we were writing this from scratch with this new requirement, what would we build?"
- Propagate the change through every reference: types, docs, examples, rationale sections
- Think about the whole redesign, then deliver it incrementally

This is the method for preserving option value when integrating changes into an existing design.
