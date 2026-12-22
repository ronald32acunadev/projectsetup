---
name: pumba-hosted-only
description: "Use for /pumba-hosted-only or a request for Pumba setup with hosted models only, without local models."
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

- **Hosted-only override**: this replaces only the Delegation Hierarchy of `AGENTS.md`, and its rule that the delegated implementer writes tests, for this session.
  - Never call `pumbastudio`, `pumbalama`, or `scripts/ask_local_llm.py`, even when they are available.
  - **Planner and reviewer**: the model the user selected in the agent. It explores, writes the backlog, prepares each request, reviews every diff, and runs the checks. It does not write source code or scripts.
  - **Tests**: the selected model writes and edits tests itself, deriving them from the approved acceptance criteria and following `.agents/code-generation-instructions.md` and the QA contract of `AGENTS.md`. Never delegate tests to the implementer.
  - **Implementer**: for every creation or edit of source code and scripts (mechanical code edits included), delegate to the lightest model the current agent offers, chosen at request time through its supported model-selection or delegation mechanism, with reasoning effort set to high. Never assume or hardcode a model name. Report the selected model and effort, or that they could not be set or verified.
  - Send the implementer the same prompt `AGENTS.md` defines for code requests: `.agents/code-generation-instructions.md`, then `.agents/local-llm-prompt-rules.md` as its system message, plus the Library Context Brief, the task, the verification contract, and the explicit list of allowed files. It creates and edits only those files and reports the changed paths; reject any change outside them.
  - If the agent cannot select a lighter model or set high effort, say so and ask the user to select one or explicitly authorize the current model before any code is written.

## Response style

For this invocation's user-facing reply, follow
`{{PROJECTSETUP_DIR}}/.agents/global-skills/response-style.md`.
If unavailable, use the client's default formatting and continue.
