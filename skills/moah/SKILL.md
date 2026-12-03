---
name: moah
description: Maintain a linked Markdown knowledge base when integrating primary sources, organizing project plans and handoffs, or verifying that a migration preserves task provenance.
---

# Moah

Start at the named page, plan, or source ID. Read the relevant section. For an unfamiliar name, search the scoped Markdown files for its title, aliases, or definition and read a few surrounding lines. Confirm the meaning in context before linking a concept. Keep ambiguous matches separate.

When integrating a fragment, keep its wording and source location with each confirmed mention. Reuse an existing page for an alias with the same meaning. If no page fits, propose one with the source attached. Reprocessing the same passage should preserve its identity.

Record a fact or decision once, on the page that owns it. Link the relevant passage to a stable page or heading and, where needed, the originating source and revision. For private material use a safe locator. Preserve the difference between a proposal, a decision, and a verified result.

Keep the goal, current decisions, open gates, and links to detailed contracts or evidence in the project plan. Give each independently used contract its own file. Link directly to it from the plan and wherever else it is needed. Keep existing paths and heading targets when splitting it. Link each child plan or part to its parent. Use a direct wikilink from each wiki handoff to its plan or stable section and to the project hub when distinct. Keep per-task inventories out of the hub.

Find incoming links from current files on demand. In projects-wiki run `python3 scripts/wiki.py backlinks <page>` from the wiki root for exact wikilinks. A name match can also find an unlinked mention. Return only the paths, lines, and excerpts needed for the question. Use an existing index or graph within its documented corpus and revision.

For a migration, compare stable IDs and representative lookups against the verified source revision. Run tools that rebuild data or write query logs on a disposable copy. Check target pages and headings after moving content, including links from existing handoffs.

Before retiring a journal, rehearse recovery from a real source key alone. For a chat message use the conversation and message IDs and identify the revision. Follow the evidence to the task, decision and rationale, deferred items, accepted results, and next action. Record the first missing link. Keep unique source material and operational state needed for replay, deduplication, or delivery. Delete only the material explicitly authorized after verifying coverage for that material and a restorable copy.
