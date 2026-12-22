# Shared setup contract

Resolve the central directory from the absolute path in the invoking skill.
Read its AGENTS.md in full. If missing, stop and tell the user to rerun the
installer from the new checkout. Apply the entire contract, including backlog
approval, branches, verification and the library brief, not a summary.

Read the active project's AGENTS.md, CLAUDE.md or GEMINI.md where present.
Project rules take precedence over central defaults; report conflicts that
change behavior. Never silently switch provider modes. If a rule would require
a provider the user excluded, pause rather than contacting it.

Resolve .agents/code-generation-instructions.md, .agents/local-llm-prompt-rules.md,
.agents/local-llm-guide.md and scripts/ask_local_llm.py from the central directory.
Keep backlogs, branches, .context/, code and commits in the active project.
Record reusable rejection guidance only in the central prompt rules and
project-specific findings in Engram; never record secrets. Do not copy rules
or install anything on activation.
