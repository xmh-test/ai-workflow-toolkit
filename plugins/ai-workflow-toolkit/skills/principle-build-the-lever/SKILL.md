---
name: principle-build-the-lever
description: "【通用】把重复手工操作和验证转成可复跑的方法或工具。原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围"
---

**通用 · 构建复用工具**　原则本身无需特定软件，具体操作遵循所在任务的工具与授权范围

# Build the Lever

When the work isn't trivial, build the tool that does it (a codemod, script, generator, or rerunnable check) instead of doing it by hand. The bar is triviality, not repetition. Skip the tool only for a couple of obvious edits.

- Do the first unit by hand, then build the tool and prove it by rerunning it on that unit. Make it safe to rerun.
- A deterministic tool beats fan-out. When you do fan out, write the recipe, the verification contract, and the fences as one skill the delegates read and cannot edit.
- Applying this produces a file. No script, codemod, generator, or delegate skill in the diff means you didn't apply it. Commit it when the work outlives the session.
- Build the smallest script that does or proves the job, never a framework.
