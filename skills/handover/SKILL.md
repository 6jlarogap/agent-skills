---
name: handover
description: Save or resume the canonical project handoff at checkpoints, session close and ownership transfers.
---

# Handover

Use the project's existing canonical Markdown handoff in the brain graph. Resolve its path from the project plan or index. Follow the project's linking and indexing conventions and keep one writer. If the plan also serves as the handoff, update it in place.

## Save

- Before risky or long-running operations, checkpoint the last verified state and the intended operation. Before transferring ownership or ending any session, save the current state, including completed work.
- Put the current objective and completion status first. Record verified results, changed artifact paths, checks and outcomes, blockers, pending operations and authorization limits. For pending work, include a non-secret job ID or status path when available.
- Distinguish verified facts from assumptions and proposals. Keep one line per side question with its answer or open status. Omit secrets, transcripts and reasoning.
- Include a self-contained resume prompt with the required paths and exact next action. If the task is complete, say whether anything remains.

## Resume

Read the canonical handoff first. Recheck only mutable state needed for the next action. Check the recorded status of pending external operations. Skip confirmed completed steps. If the outcome is unknown and a retry could duplicate its effects, keep the operation pending. Continue within the granted scope and limits.

## Commit and report

After updating the handoff, commit only this task's handoff changes in the existing repository. Preserve unrelated staged and working-tree edits, including edits to the same file. Skip unchanged files. If the commit fails, retain the handoff. Never initialize a repository or push without authorization.

Report only the commit hash or error for the commit operation. End the final reply with the handoff path and required user action, or `None`.
