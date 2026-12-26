---
name: correct
description: "Find mistakes agents keep repeating. Prove each proposed check catches a real past mistake and allows a valid example."
---

# Correct

The operator keeps correcting agents for the same mistakes. For a review or proposal, report the evidence and suggested checks only. Apply fixes only within the authorized scope.

For code, use the repository guidance below. For data, documents or workflows, trace the [first wrong step](../work-quality/references/principle-fix-root-causes.md) and apply the same order to source data, templates, validation and examples.

## Find the mistake classes

First, read the relevant examples, corrections and available history in scope. Group the mistakes into classes. A class counts once it has happened twice. Cite both occurrences.

## Fix each class at the highest level that works

1. **Eliminate it with architecture.** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails. Replace hand-synced lists with one source of truth. Delete old ways and dead code an agent would copy.
2. **Enforce it with types so the bad state can't be written.** If bad code still compiles, add a lint or CI check whose error names the file, type, or function to use instead. If the pattern is already common, fail only when a change adds more.
3. **Test the behavior.** Fix or delete any test that still passes when the behavior it checks breaks, or that fails when only the internals change.
4. **Write docs or agent rules last, only for judgment calls.** Nothing fails when an agent skips them.

## Fix and prove

Start with the most frequent classes. Prove each new check fails on a real past mistake and passes on a legitimate input. Report checks you could not run. Do not commit, publish or change project policy by default.

## Keep the rule table small

Pair each rule with what enforces it in the report. If the rule was already there and nothing enforces it, fix it at the highest level that works. [Encode lessons in structure](../work-quality/references/principle-encode-lessons-in-structure.md) before adding prose.

**Reply:** each class with its evidence, the level you picked, and why a higher level didn't work.
