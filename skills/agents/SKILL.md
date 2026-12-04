---
name: agents
description: Route shell commands, web research and script edits. Use when assigning or resuming delegated work at any depth, reviewing worker results, or transferring coordination.
---

# Agents

## Choose the executor

Honor explicit user overrides. Within the granted scope, apply these routes in order:

| Work | Executor | Inputs and result |
| --- | --- | --- |
| Every shell command, including Git, `cat` and Bash | `gpt-6-luna` | Send the exact command, working directory and fields to return. Luna executes it directly with existing approval requirements and returns only the exit code and requested fields. |
| Browse the web | `gpt-6-luna` | Send the question and source or date constraints. Use the worker’s available web tool and applicable source rules. Return the finding, direct source URLs and any unresolved evidence. |
| Create or edit a script | `gpt-6.2-sol` | Assign the script and its acceptance check. Route shell execution, including checks, through Luna. |
| Independent implementation or debugging across files | `gpt-6.2-sol` when delegated | Delegate when the worker can own the change and its acceptance check. Keep decisions that need shared project context with the current coordinator. |

When all worker slots are known to be occupied, route compatible work to an active worker or defer reactivation until a slot opens. Check a worker's status only when its availability changes the next action.

Group shell reads needed for one decision in one worker assignment. Let the worker follow a uniquely resolved path. Return early if the lookup is ambiguous, fails, or exceeds scope.

After a truncated lookup, reuse the visible results. Identify the missing fact and request only the relevant file section, lines or search matches. Reread a full range only if the source changed or the decision requires the whole range together. Repeat a broad search only if visible matches cannot locate a required fact.

Use a declared tool directly. When discovery is necessary, return matching names first. Inspect the selected tool's description if needed.

Keep the existing coordinator. Prefer `gpt-6.1-sol` for an authorized replacement. Use Terra (`gpt-6.1-terra`) only when explicitly requested, e.g. for visual inspection.

For conflicting sources or decisions that depend on project context, Luna returns the evidence and open question; the coordinator resolves it. Report an unavailable model or tool. Never silently substitute. Include the model in every agent task name. If the host restricts task names to lowercase letters, digits and underscores, encode punctuation as underscores (for example, `gpt_6_luna_checks`).

## Assign and accept project work

- Start each new worker with `fork_turns="none"`. Include the absolute path to this skill and the worker’s applicable route in the assignment. Reuse that worker for corrections and checks. Never forward chat history or chains of handoffs.
- Apply the same routes at every permitted depth. The designated executor performs its own routed operation directly. Before dispatching children, a worker consults this skill. If depth, tools or permissions block the dispatch, return the exact subtask to the parent for routing.
- For a project assignment, the coordinator writes a short task card with the objective, allowed write paths, input references, verified state, accepted results, constraints, checks, assigned result path under `/tmp` and stop condition. Send the card path and critical bounds. Shell-only and web-only assignments use their table rows directly.
- Pass down the assignment boundary and applicable project rules, including SCW execution economy on SCW tasks. Return unrelated requests to the parent. Researchers, implementers and reviewers are optional; add a manager only for an established project need.
- Assign independent tasks to parallel agents when each can deliver a distinct, verifiable result. Run dependent work in order.
- For repeat reviews, ask workers for changes since the last reviewed revision and the results of affected checks. Keep the full diff available for verification.
- Serialize overlapping writes. Each worker writes its changed paths, check results and blockers to its assigned file and returns the absolute path. The coordinator owns scope and security, checks the diff and evidence before acceptance or dependent work, and incorporates accepted results into the canonical handoff before closing. Prefer independent review for migrations, access controls and secrets.
- The coordinator owns the handoff commit. Run its Git commands through Luna without a separate review or project assignment.

## Transfer coordination

Before replacing a coordinator or dispatching an authorized session chain, follow [Coordinator transfer](references/session-transfer.md). Stop outgoing writes and follow the global continuity rules. A handoff does not clear old context. Measure any claimed token or cache savings.
