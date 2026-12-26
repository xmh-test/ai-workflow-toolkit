# Show me your work

Keep one canonical log when a long task needs later review or the user asks for one. In read-only or advice-only work, summarize decisions and evidence in the reply without writing a file. Keep private data and credentials out of the trail.

## The format

A single TSV file, one row per decision. Cells stay single-line. Evidence is a pointer, not prose.

Use the [template](decision-log-template.tsv) for the header. The helper writes it automatically. Columns follow.

- **ts.** ISO8601 timestamp.
- **phase.** The phase or workstream.
- **decision.** What was chosen or done, one line.
- **why.** The reason in plain words. If a principle drove it, say it plainly, not as a jargon tag.
- **evidence.** A link or path that proves it: commit SHA, PR number, `file:line`, or an artifact, trace, or screenshot path. Never a paragraph.
- **result.** The outcome or predicate state: `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

For a causal claim, cite the actual step that produced the result (for example, a formula or execution trace). A calculation that reproduces the number proves it is possible. Without evidence of the original step, record the cause as `INCONCLUSIVE` in the log and the reply.

An example, plain-spoken so a reviewer reads it at a glance.

```
ts	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	frame	counted the work first, about 100 components and roughly 75 hours	wanted to know the size before starting a long run	commit 3a9f1c2	found 5 things to sort out before starting
2026-05-24T09:40:00Z	harness	took screenshots of the old version before changing anything	so we can compare old against new and catch any visual change	scripts/snapshot.sh, baseline/	saved 120 reference screenshots
2026-05-24T11:15:00Z	widget	moved the widget styles over without changing how it looks	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	looks identical, tests pass
2026-05-24T12:30:00Z	widget	threw out a helper's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## Logging a row

Write each entry the way you'd tell a teammate what you did. Plain words, concrete actions, no AI speak or abstract jargon.

With Bash, use the [helper](../scripts/log.sh) from the skill directory as `bash scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>`. Resolve the output path in the authorized work directory, outside the installed plugin. It stamps `ts`, writes the header on first use, strips stray tabs/newlines, and prefixes any cell starting with `=`, `+`, `-`, or `@` with a single quote. Without Bash, use the same safeguards when writing rows.

Log decision points and checkpoints, not every action: a fork chosen, a unit completed with its verification result, a pivot or revert with its trigger, a blocker surfaced, a gate fixed. For loop runs, one row per iteration. Skip the trivial and self-evident.

A run is one agent conversation, including its later turns and any summary of it. A pickup, a replacement agent, or a new chat starts a new run. When a run adds to a log that already has rows, its first row has phase `start`, and so does its first row after another run's `start` row. So a run that comes back to a log in a later turn first reads the log's last rows to see whether another run wrote since. A `start` row names the `ts` range of the rows before it that this run did not write, and its evidence names this run, such as its agent id. Use phase `start` for nothing else.

## Where it lives

By default the log is a working artifact, not committed. Keep it at `decisions.tsv` in the work dir, or `.audit/<task-slug>.tsv` when several efforts run at once, and leave it out of git.

Commit the log only if the user requests it and the repository permits the content.

## Rules

- Append-only. A wrong call gets a new row that supersedes it. Never edit or delete history.
- Prefer evidence produced by reproducible checks (see [Encode Lessons in Structure](principle-encode-lessons-in-structure.md)).

## Audit the log against the run

Before handing back, check the trail against the visible conversation, authorized records, and actual artifacts. Flag unavailable evidence. Check only the rows from this run.

- Check that every row maps to a real decision or action.
- Open each evidence pointer exactly as recorded and check that it supports the claim.
- A fork, pivot, or abandoned approach that shaped the work but isn't logged is a gap. Add it.

Correct the log, not the story. The audit never edits or removes a row, even an invented one. When a row records neither a real decision nor a real action, or its claim or evidence is wrong, add a row that supersedes it with what actually happened and a pointer that resolves. This audit does not check rows outside this run's stretches. If this run's own work shows one of them is wrong, supersede it like any wrong call.

## Independent review

When requested and authorized, have an available independent reviewer check the trail against the permitted evidence. Ask them to flag weak evidence, missed verification, risky changes and omissions. Name the reviewer only if known. Distinguish self-checks from independent review and report unresolved concerns.

## Reviewing the trail

Read top to bottom, follow the evidence pointers, spot-check. GitHub renders a committed TSV as a table. `column -s$'\t' -t decisions.tsv` renders it in a terminal.

## Composing this skill

Other workflows can refer to this file for the log format.
