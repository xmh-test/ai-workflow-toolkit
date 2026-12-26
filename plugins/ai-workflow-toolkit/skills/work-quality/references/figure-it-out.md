# Figure it out

When the task matches no playbook, design one. The first deliverable is the workflow itself, a sequence of phases that scales rigor to the task, tests hypotheses, and leaves a decision trail a human can audit after stepping away.

## Start

Read the relevant principles linked from work-quality. Track the phases below in the task plan.

## Phase A: Frame

Ground first, then commit. Don't start the run until you can state:

- The definition of done as a falsifiable predicate (see [Prove It Works](principle-prove-it-works.md)).
- Scope, quantified: rough units and effort, plus the blockers grounding surfaced.
- The rigor level, biased high. One-way doors and high blast radius get more. Reversible low-stakes steps get less. Rigor is gates and artifacts, not "try harder".

Present the framing and tradeoffs before committing to a long run. Proceed within the agreed scope and permissions. Reserve checkpoints for decisions the user owns.

## Phase B: Design the workflow

Decompose into independently verifiable units. Sequence the riskiest unknown first.

- Build the verification harness before the work, with the baseline captured from the pre-change state, so the check reads as "old value vs new value".
- For hard-to-reverse choices, compare alternatives against the same criteria. Use a small experiment where it can settle the choice.
- Keep independent experiments isolated. Delegate only when authorized and supported.
- Write the designed phase list down. That list is what the human reviews.

For a plan-only request, stop here. When execution is in scope, run each step under the Phase C loop discipline and record material decisions as they happen.

## Phase C: Run the loop

Each unit is an experiment. State the hypothesis, make the smallest change, measure against the predicate on the real artifact, and keep it if it advanced. Undo only your own unsuccessful changes when safe. [Verify each unit](principle-sequence-verifiable-units.md) before starting the next.

- Verify by inspecting the artifact, never a self-report. When something passes too easily, suspect the observation method before the system.
- Pair delegated work with a judge. If a worker games the gate, reset and harden the contract. If the gate itself is wrong, fix the gate in its own change rather than routing around it.
- A verdict is VERIFIED, NOT VERIFIED, or INCONCLUSIVE. Inconclusive is not a pass. Don't hide a negative.

## Phase D: Keep the audit trail

For a requested audit or a long run needing review, use [Show me your work](show-me-your-work.md). Otherwise keep the key evidence with the result.

## Phase E: Verify and hand back

Check the whole against the Phase A predicate on the real product. Where in scope, [encode recurring corrections](principle-encode-lessons-in-structure.md) as a gate, a lint rule, a check, or a script.

Return the playbook, why the level of rigor fits, the decision-trail path if created, what was verified against the predicate, and what remains open.
