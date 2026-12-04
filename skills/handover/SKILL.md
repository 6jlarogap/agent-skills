---
name: handover
description: Save or resume the canonical task handoff at checkpoints, session close and ownership transfers.
---

# Handover

Use one stable Markdown handoff and one writer per independent task. Before writing, verify that the destination is the task's dedicated record or a plan serving as its handoff. If you reached a project or category hub, find or create the task record.

## Save

Keep each checkpoint short. Replace superseded status with the current result, evidence and next action. Git retains prior checkpoints.

For a wiki handoff, apply [moah](../moah/SKILL.md) before drafting. Read the owning pages. Keep the outcome, open questions and next action in the task record. Satisfy the detail requirements below with direct links to the owning sections, artifacts or verified revisions. Preserve unique evidence and source keys before shortening a record. Before saving, follow the links from the task to its decision and evidence, and check that its source key still finds the task when one exists.

- Update the same task record at every checkpoint, including after resuming. Before risky or long-running operations, checkpoint the last verified state and the intended operation. Before transferring ownership or ending any session, save the current state, including completed work.
- Carry unresolved questions into the first section after the title at every update. Omit this section when all questions are resolved. Follow with the current objective and completion status. Record verified results, changed artifact paths, checks and outcomes, blockers, pending operations and authorization limits. For pending work, include a non-secret job ID or status path when available.
- Distinguish verified facts from assumptions and proposals. Keep one line per side question with its answer or open status. Omit secrets, transcripts and reasoning.
- Include a self-contained resume prompt with the required paths and exact next action. If the task is complete, say whether anything remains.

## Resume

Accept `handover <absolute-path>` or `handover <commit-id>` in a new session. For a path, use the rest of the line verbatim, including spaces. For a full or abbreviated commit ID, resolve it in the handoff repository (`~/projects-wiki` on this host) and identify the task record from the commit's changed paths. Ask for the path if the reference is ambiguous. Read the current task handoff at the resolved path first. If the path is unknown, locate the record from its project using moah. Recheck only mutable state needed for the next action. Check the recorded status of pending external operations. Skip confirmed completed steps. If the outcome is unknown and a retry could duplicate its effects, keep the operation pending. Continue within the granted scope and limits.

## Commit and report

After updating the handoff, commit only this task's handoff changes in the existing repository. Preserve unrelated staged and working-tree edits, including edits to the same file. Skip unchanged files. If the commit fails, retain the handoff. Never initialize a repository or push without authorization.

Give the required user action, or `None`, and the next step. End with a clickable Markdown link to the canonical handoff's absolute path and its short, unambiguous commit ID beside it in inline code. The ID can be pasted after `handover` in a new session. For an unchanged handoff, use the last commit for that file. On commit failure, report the error beside the link and give a copyable `handover <absolute-path>` prompt. If the handoff is unavailable, report the blocker.
