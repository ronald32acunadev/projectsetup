<div align="center">

<img src="docs/assets/pumba-logo.jpg" alt="Pumba orange boar logo" width="120">

# <img src="docs/assets/pumba-heading.svg" alt="" width="40">projectsetup

**Seven skills for AI coding agents: plan first, choose local-first or hosted-only coding, and verify each change.**

Antigravity · Claude Code · Codex · Cursor · OpenCode

</div>

A reusable project setup template for AI coding agents. It ships one set of agent rules, a backlog-first workflow, local-model code delegation tooling, and a README skill that work the same way in every agent above. You keep one source of truth for how agents plan, branch, and delegate code, instead of a separate configuration per agent and per project.

> [!NOTE]
> This is a template, not a standalone CLI. Its tests cover scripts, skill metadata and shared rules. Projects that reuse it add their own commands.

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">Contents

- [Quick start](#quick-start)
- [What is included](#what-is-included)
- [Skills and commands](#skills-and-commands)
- [Core rules and workflow](#core-rules-and-workflow)
- [Local-model code delegation](#local-model-code-delegation)
- [Library docs cache and Engram](#library-docs-cache-and-engram)
- [Sync invariant and verification](#sync-invariant-and-verification)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">Quick start

There are two ways to use the template. The global skills keep every project pointed at this folder, so rule changes here reach all projects with nothing to copy.

### <img src="docs/assets/pumba-heading.svg" alt="" width="26">Option A: global skills (recommended)

Keep this checkout at a stable path. Initialize your agent first so its config
folder exists. From this checkout, preview the targets, then install:

```bash
./scripts/install_skills.sh --dry-run
./scripts/install_skills.sh
```

On Windows, use the PowerShell installer (Windows PowerShell 5.1 or PowerShell 7+); it installs into `%USERPROFILE%` and needs no `sh`:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\install_skills.ps1 -DryRun
powershell -ExecutionPolicy Bypass -File scripts\install_skills.ps1
```

Check for seven installed or unchanged entries per detected agent. Start a
fresh session in the **target project**. Use the skill picker if the client
does not support slash commands. Natural-language routing depends on client
discovery; use the exact name to remove ambiguity. These are chat prompts,
not terminal commands.

| Skill | What it does |
| :--- | :--- |
| `/pumba-local-first` | Reads this folder's `AGENTS.md` and applies all of it for the session: backlogs, branches, story and QA contracts, local-model delegation, and self-learning. Rejected local-model answers add a rule to the central `.agents/local-llm-prompt-rules.md`, shared by all projects. Writes no files into the project. |
| `/pumba-hosted-only` | Same rules without local models: the model you selected in the agent plans, reviews, and writes the tests, and the lightest model the agent offers, at high reasoning effort, creates and edits source code and scripts. Never calls LM Studio, Ollama, or `ask_local_llm.py`. |
| `/pumba-update-readme` | Runs the [`update-readme`](.agents/skills/update-readme/SKILL.md) skill on the current project's README. |
| `/pumba-doctor` | Check the central path, installed skills and available tools without connecting to providers. |
| `/pumba-git` | Identify pending work and propose focused commits and PR checks without staging or pushing. |
| `/pumba-review` | Review a specific diff for defects and security issues without editing it. |
| `/pumba-release` | Propose a version and changelog from local tags without tagging or publishing. |

#### <img src="docs/assets/pumba-heading.svg" alt="" width="22">Example session

1. **Verify:** `/pumba-doctor Diagnose my setup.` If the skill is missing, check the installer output and the folders below first.
2. **Start:** In a new Git project, choose **one** setup mode. Try `/pumba-hosted-only Plan a task tracker using hosted models only.` For local-first coding, configure the [MCP servers](#mcp-server-setup) and choose `/pumba-local-first` instead.
3. **Feature:** “Add a due date to each task.” Review the proposed backlog and choose all stories or one at a time before implementation.
4. **Bug fix:** “A task due today appears overdue. Reproduce it and propose a regression test.” A diagnosis alone does not authorize edits.
5. **Prepare delivery:** `/pumba-review Review the staged diff.` Then `/pumba-git Prepare my PR.` If nothing is staged, specify the intended branch range instead.
6. **Document and release:** `/pumba-update-readme Document due dates.` After committing the intended changes, try `/pumba-release Prepare release notes.` Without a baseline, supply the project's version policy. Publication is separate.

The installer writes a small `SKILL.md` per agent that holds this folder's absolute path. It installs only for agents whose config folder exists:

| Agent | Config folder | Skills folder |
| :--- | :--- | :--- |
| Claude Code | `~/.claude` | `~/.claude/skills` |
| Codex | `~/.codex` | `~/.codex/skills` |
| OpenCode | `~/.config/opencode` | `~/.config/opencode/skills` |
| Antigravity | `~/.gemini/config` | `~/.gemini/config/skills` |

| Flag | Description |
| :--- | :--- |
| `--dry-run` | Prints what would change, prefixed with `[dry-run]`, and changes nothing. |
| `--uninstall` | Removes only the skill folders this installer created. |
| `-h`, `--help` | Prints the usage line. |

The PowerShell installer takes `-DryRun`, `-Uninstall`, and `-Help` with the same behavior, uses the same marker, and writes this folder's path with forward slashes (`D:/path/to/projectsetup`).

After updating the checkout, rerun the installer for new or changed templates
or a moved checkout. Edits to centrally referenced rules need no reinstall.
On upgrade, each old setup command is removed only after its replacement succeeds.
Preview changes with `--dry-run` or `-DryRun`. Uninstall checks both generations.
Unmanaged commands are reported as conflicts; unrelated files stay in place.
An unmanaged folder produces a `conflict` and exit code 1; inspect it before
retrying. To remove managed skills, preview with
`./scripts/install_skills.sh --dry-run --uninstall`, then omit `--dry-run`.
On PowerShell use `-DryRun -Uninstall`, then `-Uninstall`. Other files remain.

### <img src="docs/assets/pumba-heading.svg" alt="" width="26">Option B: copy into a project

1. Copy the template files into the root of your project:

   ```bash
   cp -r AGENTS.md CLAUDE.md .agents .opencode scripts /path/to/your-project/
   ```

2. Add your project's architecture, dependencies, and commands to the `## Project Context` section of `AGENTS.md`.
3. Copy the same `AGENTS.md` to `.agents/rules/AGENTS.md`, then confirm both files are identical:

   ```bash
   git diff --no-index AGENTS.md .agents/rules/AGENTS.md
   ```

   No output means they are in sync.

4. Register the local-model MCP servers in your agent (see [MCP server setup](#mcp-server-setup)).

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">What is included

```text
.
├── AGENTS.md                         # Canonical, agent-neutral rules
├── CLAUDE.md                         # Claude Code-specific guidance (imports AGENTS.md)
├── .agents/
│   ├── rules/AGENTS.md               # Byte-identical copy of AGENTS.md
│   ├── local-llm-guide.md            # Guide for prompting a 32k-context local model
│   ├── local-llm-prompt-rules.md     # System message for every local code request
│   ├── code-generation-instructions.md  # Best practices sent with every code request
│   ├── global-skills/                # Templates for pumba-* skills, rendered by the installer
│   └── skills/update-readme/         # README audit/update skill
├── .claude/
│   ├── commands/update-readme.md     # Exposes the skill as /update-readme in Claude Code
│   ├── skills/sync-llmtuner/         # Project skill for the llm-tuner site
│   └── launch.json                   # Claude Code preview server configurations
├── .opencode/commands/update-readme.md  # Exposes the skill as /update-readme in OpenCode
├── docs/userstories/                 # One backlog per feature
├── scripts/
│   ├── ask_local_llm.py              # Fallback client for local models
│   ├── configure_ollama_models.sh    # Owner-specific Ollama model-path setup
│   ├── install_skills.sh             # Installs pumba-* skills into every agent
│   └── install_skills.ps1            # Windows PowerShell version of install_skills.sh
└── tests/                            # Script, installer and skill contract tests
```

| File | Purpose |
| :--- | :--- |
| [`AGENTS.md`](AGENTS.md) | Rules every agent reads at session start: language, backlog approval, story and QA contracts, code delegation, library docs. |
| [`CLAUDE.md`](CLAUDE.md) | Claude Code tool names, script usage, and repository hygiene. |
| [`.agents/local-llm-guide.md`](.agents/local-llm-guide.md) | Project-independent guide: token budget per request, one unit per request, request structure. |
| [`.agents/local-llm-prompt-rules.md`](.agents/local-llm-prompt-rules.md) | Short rules pasted into the system message. A rule is added each time a review rejects part of an answer. |

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">Skills and commands

| Skill | Location | Invocation |
| :--- | :--- | :--- |
| `update-readme` | [`.agents/skills/update-readme/SKILL.md`](.agents/skills/update-readme/SKILL.md) | `/update-readme` in Claude Code ([`.claude/commands/update-readme.md`](.claude/commands/update-readme.md)) and OpenCode ([`.opencode/commands/update-readme.md`](.opencode/commands/update-readme.md)) |

`update-readme` audits, creates, or updates `README.md` and any `README.<lang>.md`. Its core rule: every command, flag, and path in a README must be proven by repository files.

| Reference | Defines |
| :--- | :--- |
| [`archetypes-and-checklists.md`](.agents/skills/update-readme/references/archetypes-and-checklists.md) | Which sections a README has, per project type. |
| [`visual-format.md`](.agents/skills/update-readme/references/visual-format.md) | House visual style: `#top` anchor, centered hero (mark, wordmark, 4 `for-the-badge` pills on `#1F2937`, `&bull;` nav bar), `>_` / `>_•` heading SVGs, icon dividers, back-to-top links, Mermaid theming, alerts, and footer mark. |
| [`best-practices.md`](.agents/skills/update-readme/references/best-practices.md) | Sourced README verification checklist (GitHub Docs, Standard Readme, Make a README). |

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">Core rules and workflow

All rules are in [`AGENTS.md`](AGENTS.md). The essentials:

| Rule | Summary |
| :--- | :--- |
| Language | Code, comments, docs, and commit messages are in English. Only translations (`README.es.md`, i18n catalogs) use other languages. |
| Backlog approval | Before implementing, the agent saves a backlog of user stories (`US-01`, ...) to `docs/userstories/<feature-name>/README.md` and asks for approval. |
| Backlog branches | On approval, pending work on a non-protected branch is committed and pushed, then `feature/<feature-name>` is created from it. Protected branches (`main`, `master`, the remote default) never get agent commits. |
| Execution mode | The user chooses **all stories** (implemented in dependency order without asking again) or **one at a time** (stop for approval after each story). |
| Story readiness | Each story has an actor, goal, and value; acceptance criteria with IDs such as `US-01 / AC-01`; and a verification method. No invented business rules. |
| Unit tests | In both modes, identify each module's language, runtime, versions and existing runner. Consult official guidance for those versions and record sources, discovery, isolation, assertions and edge cases in the testing brief. Use the target language for unit tests; keep cross-language integration coverage. Report missing evidence instead of guessing or adding a framework. |
| QA evidence | Tests derive from acceptance criteria or regression risks. Observe a failing test before implementing when a deterministic test exists. A story is complete only with observed evidence in its story file; a story that changes executable code also needs committed, passing tests for its criteria (docs and config stories use structural or manual checks). |
| Roles | A reasoning model plans and reviews. Code is created and edited by a local model first, then by the lightest hosted model at high reasoning effort; the planner writes code only with explicit user authorization. |
| Commits | Conventional Commits, no AI attribution lines. |

### <img src="docs/assets/pumba-heading.svg" alt="" width="26">Workflow per change

```mermaid
flowchart TD
    A[Request] --> B[Explore and write backlog<br/>docs/userstories/feature-name/README.md]
    B --> C{User approves?<br/>all stories or one at a time}
    C -- revise --> B
    C -- approved --> D{Current branch<br/>protected?}
    D -- no --> E[Commit and push<br/>pending work]
    D -- yes, with pending work --> F[Ask what to do<br/>with pending files]
    E --> G[Create feature/feature-name<br/>commit backlog first]
    F --> G
    G --> H[Library Context Brief]
    H --> I[Local model writes code]
    I --> J{Review passes?}
    J -- no --> K[Add rule to<br/>local-llm-prompt-rules.md]
    K --> I
    J -- yes --> L[Apply, run acceptance checks,<br/>record evidence in story file]
```

> [!WARNING]
> Agents never commit or push to protected branches (`main`, `master`, the remote default). Merges and pull requests stay with you.

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">Local-model code delegation

Source code, tests, and scripts, new or edited, are delegated to a local model. Every request carries `.agents/code-generation-instructions.md` and then `.agents/local-llm-prompt-rules.md`. Local models return full files or anchored replacement blocks that the agent applies; a hosted implementer with file tools edits only its allowed files, and the agent reviews the diff. Docs, config, and commit messages are written by the agent. Model names are never hardcoded: the agent uses whichever model is loaded.

```mermaid
flowchart LR
    R[Code request] --> S[pumbastudio<br/>LM Studio :1234]
    S -- unreachable or fails --> O[pumbalama<br/>Ollama :11434]
    O -- unreachable or fails --> H[Lightest hosted model<br/>high reasoning effort]
    S -. MCP timeout .-> P[scripts/ask_local_llm.py]
    O -. MCP timeout .-> P
```

| Priority | Provider | Server | Port | MCP tool (Claude Code name) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `pumbastudio` | LM Studio | `1234` | `openai_chat` (`mcp__pumbastudio__openai_chat`) |
| 2 | `pumbalama` | Ollama | `11434` | `chat_completion` (`mcp__pumbalama__chat_completion`) |
| 3 | Lightest hosted model, high reasoning effort | Current client | n/a | Client's own delegation mechanism |

### <img src="docs/assets/pumba-heading.svg" alt="" width="26">MCP server setup

```json
{
  "mcpServers": {
    "pumbastudio": {
      "command": "npx",
      "args": ["-y", "@mzxrai/mcp-openai@latest"],
      "env": {
        "OPENAI_BASE_URL": "http://127.0.0.1:1234/v1",
        "OPENAI_API_KEY": "sk-lm-local"
      }
    },
    "pumbalama": {
      "command": "npx",
      "args": ["-y", "ollama-mcp-server@latest"],
      "env": {
        "OLLAMA_HOST": "http://127.0.0.1:11434"
      }
    }
  }
}
```

### <img src="docs/assets/pumba-heading.svg" alt="" width="26">Fallback script: `ask_local_llm.py`

Use it when the MCP tool times out or cannot turn reasoning off. It is stdlib-only Python. It puts `.agents/code-generation-instructions.md` and then `.agents/local-llm-prompt-rules.md` in the system message, exits with an error if the instructions file is missing, and sends `reasoning_effort: "none"` unless `--think` is passed.

```bash
python3 scripts/ask_local_llm.py --user request.md --out answer.md --code-out file.py
```

| Flag | Description | Default |
| :--- | :--- | :--- |
| `--user <file>` | User message (the request). Required. | n/a |
| `--out <file>` | Where the full answer is saved. Required. | n/a |
| `--code-out <file>` | Saves the first fenced code block of the answer. Exits with code 1 if there is none. | not set |
| `--system <file>` | Extra system text, placed before the instructions and rules files. | not set |
| `--provider lmstudio\|ollama` | Local server to call. | `lmstudio` |
| `--think` | Leaves reasoning on (does not send `reasoning_effort: "none"`). | off |
| `--timeout <seconds>` | Request timeout. | `1800` |

On success it prints the model, elapsed seconds, token counts, and tokens per second.

### <img src="docs/assets/pumba-heading.svg" alt="" width="26">Ollama model directory: `configure_ollama_models.sh`

Installs a systemd drop-in (`/etc/systemd/system/ollama.service.d/models.conf`) that sets `OLLAMA_MODELS` for the system Ollama service, then restarts it.

**Owner-specific:** the model path is hardcoded to the owner's machine (`/run/media/pumba/DataBases/Models/Ollama`). Edit `MODELS` in the script before using it elsewhere.

```bash
sudo sh scripts/configure_ollama_models.sh
```

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">Library docs cache and Engram

Local models have fixed knowledge cutoffs, so every code request includes a Library Context Brief: runtime and exact library versions, the current API, recent changes, forbidden APIs, one official example, and one existing call site.

| Store | Holds |
| :--- | :--- |
| `.context/<library>@<version>.md` | Reusable references for the installed version. On a miss, the agent consults Context7 or official docs. Keep these files eligible for Git: neither mode adds ignore rules. Existing exclusions are reported, not overridden. |
| Engram (`mem_save`) | Project-specific discoveries, gotchas, decisions, and bug root causes. Never raw third-party docs. |

Before formatting a computer, commit the references you want to keep and back up the repository on another disk or a remote. The agent does not stage or publish references automatically.

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">Sync invariant and verification

The [PR workflow](.github/workflows/skills.yml) requires both `sh` and `pwsh`.
To reproduce it in a Python 3.12 virtual environment, install `pytest==9.2.0` and `PyYAML==6.0.3`
and run `python3 -m pytest tests/ -q -p no:cacheprovider`. Without PowerShell
the local suite skips its installer tests; this is not full verification.
Metadata checks cannot prove automatic activation in a particular client.

- `AGENTS.md` is canonical. `.agents/rules/AGENTS.md` must be byte-identical, and this README summarizes the rules. A rule change touches all three in the same commit.
- Verify the copy:

  ```bash
  git diff --no-index AGENTS.md .agents/rules/AGENTS.md
  ```

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">Troubleshooting

| Symptom | Cause and fix |
| :--- | :--- |
| `Cannot reach http://127.0.0.1:1234: ...` | LM Studio is not running. Start it, or retry with `--provider ollama`. |
| `Ollama has no model loaded` | Load a model in Ollama, then rerun. |
| `No code block in the answer` | The answer had no fenced code block. Check the file passed to `--out`. |
| `Run with: sudo sh ...` | `configure_ollama_models.sh` must run as root. |
| `Different configuration already exists at ...` | The script refuses to overwrite an existing drop-in. Review `/etc/systemd/system/ollama.service.d/models.conf` manually. |

## <img src="docs/assets/pumba-heading.svg" alt="" width="32">Contributing

Maintained by [@ronald32acunadev](https://github.com/ronald32acunadev). Ask questions or report problems in this repository's [issues](https://github.com/ronald32acunadev/projectsetup/issues); propose changes as pull requests against `main`.

- Follow the backlog and QA rules in [`AGENTS.md`](AGENTS.md).
- Use Conventional Commits with no AI attribution lines.
- Stage files explicitly; never use a blanket `git add`. `.atl/`, `.codegraph/`, and `.superpowers/` are local tooling state.
