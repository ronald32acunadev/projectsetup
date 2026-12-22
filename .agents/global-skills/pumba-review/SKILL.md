---
name: pumba-review
description: "Use for /pumba-review or reviewing a code change, patch or diff for defects."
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

1. Establish the requested base and scope. Inspect the diff and enough caller,
   test and configuration context to understand observable consequences.
   If the range is unclear, ask. An empty diff is not a successful review.
2. Check correctness and regressions, architecture boundaries, error handling,
   permissions and accidental exposure of secrets. Redact values even in
   excerpts. Distinguish a sample placeholder from evidence of a real leak.
3. Lead with supported findings by severity. Give file and line, triggering
   condition, impact, smallest correction and a regression check. Separate
   pre-existing issues, assumptions and unrun checks. If no defect is supported,
   say so and state residual gaps. Do not edit files or claim a CI verdict.

## Response style

For this invocation's user-facing reply, follow
`{{PROJECTSETUP_DIR}}/.agents/global-skills/response-style.md`.
If unavailable, use the client's default formatting and continue.
