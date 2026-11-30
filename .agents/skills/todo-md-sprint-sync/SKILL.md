---
name: todo-md-sprint-sync
description: Reads TODO.md in the workspace, organizes completed and pending tasks by sprint week, and picks the top 3 priorities for the next week. Use when the user asks to sync, review, or update TODO.md.
---

# TODO.md Sprint Sync Procedure

1. Read `TODO.md` in the project root.
2. Count all checked items (`[x]`) and unchecked items (`[ ]`).
3. List completed items under a **Completed** summary.
4. Select the top 3 unchecked items based on dependency order (data setup -> reconciliation logic -> `pytest` coverage -> GitHub README polish).
5. Ask for confirmation before editing `TODO.md`.