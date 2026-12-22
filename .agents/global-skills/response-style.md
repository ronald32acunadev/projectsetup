# Pumba skill responses

Style only the human-facing reply to this invocation. Keep the required content,
order, language and permissions. Do not add a banner, move findings below a
summary or carry this style into later unrelated replies.

## Choose the renderer

- **Verified native colors and sufficient contrast:** use orange `#F76F15` for
  the main result or heading, amber `#FFAD53` for next steps and command labels,
  light gray `#D1D5DB` for supporting labels and off-white `#F9FAFB` for emphasis.
  Use the client's native styling only. Leave body text in its default color.
- **Markdown or uncertain color support/contrast:** use 🟠 before the primary
  result label and 🟡 before the next action label, with bold labels and inline
  code for commands. Use only relevant labels, at most once each. Keep severity
  and status in words; markers indicate hierarchy, not success or failure.
- **Plain text, exact output or structured data:** skip decoration. Preserve
  required formats, approval prompts and literal output exactly.

Never print color codes, ANSI escapes, HTML or CSS to simulate styling.
Keep markers outside copyable commands. Do not style files, code, logs,
commit messages, PR text or other generated artifacts with this convention.
