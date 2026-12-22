---
name: pumba-local-first
description: "Use for /pumba-local-first or an explicit request for Pumba setup with local models first."
license: MIT
metadata:
  author: ronald32acunadev
  version: "1.0"
---

<!-- managed-by: projectsetup/scripts/install_skills.sh -->

## Activation

Only select this mode on an exact command or clear matching intent. For
ambiguous setup help, keep the current mode or ask before choosing a provider.
Do not select a provider for a README-only request.

Central directory: `{{PROJECTSETUP_DIR}}`. Read and apply
`{{PROJECTSETUP_DIR}}/.agents/global-skills/setup.md` first. If missing, stop
and request an updated central checkout and reinstall. Apply the following
mode for this session before performing any implementation work.

Apply the central local-first hierarchy. Never use this skill to override a hosted-only session implicitly.

## Response style

For this invocation's user-facing reply, follow
`{{PROJECTSETUP_DIR}}/.agents/global-skills/response-style.md`.
If unavailable, use the client's default formatting and continue.
