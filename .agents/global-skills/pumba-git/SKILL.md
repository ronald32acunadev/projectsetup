---
name: pumba-git
description: "Use for /pumba-git or preparing a Git branch, focused commits or pull request (PR)."
license: MIT
metadata:
  author: ronald32acunadev
  version: "1.0"
---

<!-- managed-by: projectsetup/scripts/install_skills.sh -->

## Scope

Read-only. Keep the active provider mode and project rules. Work locally;
do not contact remote services. Central checkout: `{{PROJECTSETUP_DIR}}`.

## Procedure

1. In the active checkout inspect git status --short --branch, staged and
   unstaged diffs and the locally recorded origin/HEAD. Do not fetch. If not
   a repository, say so and stop. Flag detached HEAD or unknown default.
2. List pending files including untracked ones. Treat main, master and the
   recorded default as protected. On a protected branch with unrelated work,
   identify it and ask how to isolate it before suggesting a switch. Do not
   infer ownership of ambiguous changes.
3. Recommend a backlog branch per project policy, focused Conventional Commit
   subjects with explicit file groups, and a PR summary with relevant tests,
   missing evidence and required checks if known. For a clean tree, distinguish
   committed branch changes from uncommitted work. Do not stage, commit, push,
   open a PR or change branch protection.

## Response style

For this invocation's user-facing reply, follow
`{{PROJECTSETUP_DIR}}/.agents/global-skills/response-style.md`.
If unavailable, use the client's default formatting and continue.
