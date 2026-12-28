---
name: github-issues-board
description: >-
  Manage this repository's GitHub Issues and optional GitHub Project v2 Kanban board
  using standardized labels, statuses, and issue-to-PR traceability. Use when the user
  asks to list, create, classify, assign, move, update, or close GitHub Issues or
  inspect the project board.
---

# GitHub Issues & Board Skill

Use this skill to keep GitHub Issues and the Project v2 Kanban board consistent with the team's contributor guide in `docs/GITHUB_BOARD_GUIDE.md` and `CONTRIBUTING.md`.

## Rules

1. **Issue language:** Write Issue titles and descriptions in the repository's contributor language (**Spanish** by default). Keep commit-style prefixes (`feat:`, `fix:`, `docs:`, `chore:`) in lowercase English per Conventional Commits 1.0.0.
2. **Label hygiene:** Always attach:
   - One `type:*` label: `type:bug`, `type:feature`, `type:task`, or `type:docs`.
   - One `priority:*` label: `priority:high`, `priority:medium`, or `priority:low`.
   - Optional: `status:blocked` (with an explanatory comment) or `good first issue`.
3. **Board columns (Project v2):** `Backlog`, `Ready`, `In Progress`, `In Review`, `Done`.
4. **Traceability:** When creating a branch or PR for an Issue, reference it using `Closes #<number>` in the PR body and suggest branch naming `<type>/<number>-<short-slug>`.
5. **WIP limit:** Warn the user if assigning an Issue would put more than 2 items in `In Progress` for the same person.

## Helper Script

Prefer [board.py](./scripts/board.py) over ad-hoc `gh` JSON calls. It uses only the Python standard library and supports `--dry-run`.

### Common Operations

1. **Inspect existing labels:**
   ```bash
   python .agents/skills/github-issues-board/scripts/board.py labels
   ```
2. **List open issues (optionally filtered by label):**
   ```bash
   python .agents/skills/github-issues-board/scripts/board.py list --state open
   python .agents/skills/github-issues-board/scripts/board.py list --label type:bug
   ```
3. **Create an issue (and optionally attach it to a Project v2 board):**
   ```bash
   python .agents/skills/github-issues-board/scripts/board.py create \
     --title "feat: agregar validación de formulario" \
     --body "Objetivo: ...\n\nCriterios de aceptación:\n- [ ] ..." \
     --type feature \
     --priority medium \
     --dry-run
   ```
   Remove `--dry-run` after confirming with the user when needed. Pass `--project-number <N>` (and `--owner <owner>`) to add the created Issue to a Project v2 board.
4. **Move an issue on a Project v2 board:**
   ```bash
   python .agents/skills/github-issues-board/scripts/board.py move \
     --project-number <N> \
     --issue <issue_number> \
     --status "In Progress"
   ```
5. **Verify after mutating:** Re-run `board.py list` or `gh issue view <number>` to confirm labels, assignee, and status.
