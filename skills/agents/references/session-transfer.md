# Coordinator transfer

- Require explicit authorization for a session chain. Preserve scope and usage/session limits. Decrement finite session counts before dispatch; never reset them. Continuation until blocked needs no invented session cap.
- Stop at completion, an applicable limit, actual scope/execution/approval/input blocker, unavailable tool/model, or no verified progress.
- Finish or stop workers. Save verified results, evidence, unfinished operations, blockers, exact next action, authorization/rollback bounds and a self-contained resume prompt in the canonical plan. Distinguish accepted work from proposals.
- Keep one plan writer. Outgoing coordinator records its ID, unique transfer label, successor model and `pending` state before creating exactly one successor, then becomes read-only. Use the supported separate-task tool; a child is not a replacement root.
- Send absolute plan path, transfer label, model, next block and stop conditions; never inherit the whole conversation. Successor verifies transfer and mutable state, records its ID and `active` state before writes. Older sessions check ownership before resuming.
- Verify receipt through recorded ownership or a reply: dispatch is not acceptance/completion. Check existing threads before retrying uncertain dispatch; never launch duplicates blindly.
- For a model-only change, prefer a supported next-turn override on the existing coordinator; preserve ownership and remaining budget.
- On dispatch failure, preserve checkpoint and report the error with an exact supported resume command. Continuation depends on host availability; no daemon, wrapper or scheduler without separate authorization.
