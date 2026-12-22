---
name: pumba-release
description: "Use for /pumba-release or preparing a version proposal, changelog or GitHub release notes."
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

1. Inspect local tags reachable from HEAD and the project's version policy.
   Use the latest applicable release on the target line, excluding unrelated
   packages and prereleases unless requested. Identify the baseline and range.
   If missing or ambiguous, say so, request a baseline and do not invent a
   previous version. Keep uncommitted changes out of release notes.
2. Compare commits and actual public behavior, not just commit prefixes.
   For stable semantic versions propose major for incompatible changes,
   minor for backward-compatible functionality, patch for fixes only.
   Honor project policy for prereleases and pre-1.0 versions.
3. Return the proposed version and rationale, grouped changelog, compatibility
   impact, migration notes and outstanding checks. Distinguish a Git tag from
   a GitHub release. Do not edit files, create tags, push or publish.

## Response style

For this invocation's user-facing reply, follow
`{{PROJECTSETUP_DIR}}/.agents/global-skills/response-style.md`.
If unavailable, use the client's default formatting and continue.
