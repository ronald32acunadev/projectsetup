# Windows Skill Installer

**Goal:** Windows users install, update, and remove the global `pumba-*` skills with a native PowerShell script that behaves like `scripts/install_skills.sh`, without needing WSL, Git Bash, or `sh`.

**Surfaces:** `scripts/install_skills.ps1` (new, written by the delegated implementer per `AGENTS.md`), `tests/test_install_skills_ps1.py` (new), `README.md`, `CLAUDE.md`.

## Approval and execution

- Backlog: Pending approval.
- Execution mode: Not selected.
- Implementation: Not started.

## Confirmed facts

- `scripts/install_skills.sh` installs `pumba-projectsetup`, `pumba-projectsetup-ai`, and `pumba-update-readme` from `.agents/global-skills/<skill>/SKILL.md`, replacing `{{PROJECTSETUP_DIR}}` with the repository path.
- It handles Claude Code (`~/.claude/skills`), Codex (`~/.codex/skills`), OpenCode (`~/.config/opencode/skills`), and Antigravity (`~/.gemini/config/skills`), skipping an agent whose config folder is missing.
- It only overwrites or removes folders whose `SKILL.md` contains `<!-- managed-by: projectsetup/scripts/install_skills.sh -->`; any other existing folder is a conflict and the exit code is `1`. Unknown options exit `2`.
- Report labels: `installed`, `updated`, `unchanged`, `removed`, `absent`, `skipped`, `conflict`, `warning`, with a `[dry-run] ` prefix in dry-run mode, then `Source: <repo path>`.

## Assumptions (confirm or revise at approval)

- **A1 — Runtime:** the script runs on Windows PowerShell 5.1 and PowerShell 7+, with no external modules: `powershell -ExecutionPolicy Bypass -File scripts\install_skills.ps1`.
- **A2 — Options:** PowerShell-style switches `-DryRun`, `-Uninstall`, and `-Help`, mirroring `--dry-run`, `--uninstall`, and `--help`.
- **A3 — Home folder:** `$env:USERPROFILE`, with the same relative agent folders as the shell installer (`.claude`, `.codex`, `.config\opencode`, `.gemini\config`).
- **A4 — Shared marker:** the Windows installer recognizes the same marker already in the templates, so both installers manage the same folders and the templates do not change.
- **A5 — Rendered path:** `{{PROJECTSETUP_DIR}}` is replaced with the repository path using forward slashes (`D:/Personal/projectsetup`), so rendered paths such as `{{PROJECTSETUP_DIR}}/scripts/ask_local_llm.py` stay consistent and work in PowerShell, cmd, and Git Bash.
- **A6 — File format:** rendered files are written as UTF-8 without BOM, keeping the template's line endings, so reruns report `unchanged`.

## Exclusions

- No change to `scripts/install_skills.sh` or to the templates (including the `sh <new folder>/scripts/install_skills.sh` hint inside `pumba-projectsetup`).
- No Windows port of `scripts/configure_ollama_models.sh` (systemd-only).

## Stories

### US-01 — Install and update skills on Windows

**Statement:** As a Windows user, I want to run one PowerShell script, so that every installed agent gets the rendered `pumba-*` skills.

**Status:** pending. **Dependencies:** none.

| Criterion | Acceptance condition | Verification |
| --- | --- | --- |
| US-01 / AC-01 | Given `~/.claude` exists and no skills are installed, when the script runs, then each of the three skills exists in `~/.claude/skills/<skill>/SKILL.md` with `{{PROJECTSETUP_DIR}}` replaced by the forward-slash repository path, each is reported `installed`, and the exit code is `0`. | Automated test |
| US-01 / AC-02 | Given the skills are already installed and unchanged, when the script runs again, then each is reported `unchanged` and the files are byte-identical. | Automated test |
| US-01 / AC-03 | Given a managed `SKILL.md` with different content, when the script runs, then it is reported `updated` and rewritten from the template. | Automated test |
| US-01 / AC-04 | Given an agent config folder is missing (e.g. `~/.codex`), when the script runs, then that agent is reported `skipped` and nothing is created for it. | Automated test |
| US-01 / AC-05 | Given `~/.claude/skills/pumba-projectsetup-ai` exists without the marker, when the script runs, then its content is unchanged, a `conflict` is reported, and the exit code is `1`. | Automated test |
| US-01 / AC-06 | Given a template is missing, when the script runs, then it prints `Error: Missing template: <path>`, writes nothing, and exits non-zero. | Automated test |

### US-02 — Uninstall and preview

**Statement:** As a Windows user, I want to preview or undo the installation, so that I control what the script changes.

**Status:** pending. **Dependencies:** US-01.

| Criterion | Acceptance condition | Verification |
| --- | --- | --- |
| US-02 / AC-01 | Given installed managed skills, when the script runs with `-Uninstall`, then each skill folder is removed and reported `removed`; a folder that also holds other files keeps them, loses only `SKILL.md`, and is reported `warning`. | Automated test |
| US-02 / AC-02 | Given a skill folder that does not exist, when the script runs with `-Uninstall`, then it is reported `absent` and the exit code is `0`. | Automated test |
| US-02 / AC-03 | Given any state, when the script runs with `-DryRun` (alone or with `-Uninstall`), then no file or folder changes and every report line starts with `[dry-run] `. | Automated test |
| US-02 / AC-04 | Given `-Help`, the script prints its usage and exits `0`; given an unknown option, it prints an error and the usage and exits `2`. | Automated test |

### US-03 — Document the Windows installer

**Statement:** As a template user, I want the docs to show the Windows command, so that I know how to install the skills on Windows.

**Status:** pending. **Dependencies:** US-01, US-02.

| Criterion | Acceptance condition | Verification |
| --- | --- | --- |
| US-03 / AC-01 | `README.md` shows the Windows command and its switches next to the shell command, and its file tree lists `install_skills.ps1`. | Structural readback |
| US-03 / AC-02 | `CLAUDE.md` describes `scripts/install_skills.ps1` and its tests alongside `install_skills.sh`. | Structural readback |

## Verification mapping

Tests live in `tests/test_install_skills_ps1.py`, run with `python3 -m pytest tests/ -q -p no:cacheprovider`. They call the script through `powershell` (or `pwsh`) with `USERPROFILE` pointed at a temporary folder, and skip when neither is available.

| Story / criterion or change-related regression risk | Test file and test name, or reproducible manual procedure | Observed result and evidence |
| --- | --- | --- |
| US-01 / AC-01..AC-06 | `tests/test_install_skills_ps1.py` (names set at implementation) | Pending |
| US-02 / AC-01..AC-04 | `tests/test_install_skills_ps1.py` (names set at implementation) | Pending |
| US-03 / AC-01..AC-02 | Structural readback of `README.md` and `CLAUDE.md` | Pending |
| Regression: shell installer unchanged | Existing `tests/test_install_skills.py` keeps passing | Pending |

## Log

- L1 (2026-11-30): "Hola que tengo un script de instalacion para las skills pero esta para ubuntu , necesito uno similar pero para windows"
