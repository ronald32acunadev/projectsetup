---
name: pumba-doctor
description: "Use for /pumba-doctor or diagnosing Pumba setup, missing skills or installation problems."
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

1. Identify the active client and report the central path. Check AGENTS.md,
   .agents/global-skills/setup.md and .agents/skills/update-readme/SKILL.md
   there. Compare the seven templates in .agents/global-skills with installed
   SKILL.md files in the active client's skills directory. Report each as
   present, missing, stale (wrong central path), or unchecked with a reason.
2. Check Git and the relevant installer shell by executable lookup. Check
   Python only when needed. Report client-exposed tools separately from actual
   connectivity. Never inspect credential values, print environment dumps,
   probe providers or run installers. Hosted-only does not require local models.
3. For each failure give a next step: restore a missing checkout, enable a
   missing tool, or preview and rerun the installer from the correct checkout.
   If you cannot inspect a profile, ask for the client and location instead
   of claiming success. Never overwrite an unmanaged skill.

## Response style

For this invocation's user-facing reply, follow
`{{PROJECTSETUP_DIR}}/.agents/global-skills/response-style.md`.
If unavailable, use the client's default formatting and continue.
