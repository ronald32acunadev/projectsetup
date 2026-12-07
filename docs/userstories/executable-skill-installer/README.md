# Executable Skill Installer

**Goal:** Linux and macOS users can run `scripts/install_skills.sh` directly by path (`./scripts/install_skills.sh` or its absolute path) without prefixing `sh` and without hitting `Permission denied`.

**Surfaces:** `scripts/install_skills.sh` (file mode `100755` and `USAGE` line; code edits delegated per `AGENTS.md`), `tests/test_install_skills.py` (new direct-execution tests; delegated per `AGENTS.md`), `README.md`, `.agents/global-skills/pumba-projectsetup/SKILL.md`, `.agents/global-skills/pumba-projectsetup-ai/SKILL.md`.

## Approval and execution

- Backlog: Approved (2026-12-07).
- Execution mode: All stories (1 story total).
- Implementation: Complete.

## Confirmed facts

- `scripts/install_skills.sh` already begins with `#!/bin/sh`, uses LF line endings, and resolves `REPO_DIR` relative to `$0` (`dirname -- "$0"`), so it works from any working directory.
- `scripts/install_skills.sh` is currently tracked in Git as `100644` (`-rw-rw-r--` on disk), causing `Permission denied` on direct execution.
- This repository has `core.filemode = true` and resides on an `ntfs3` mount with `acl` (without `noexec`), so executable permission bits are supported locally and tracked by Git.
- `scripts/install_skills.sh` prints `Usage: sh scripts/install_skills.sh [--dry-run] [--uninstall]`.
- `README.md` (line 37) and the `pumba-projectsetup` / `pumba-projectsetup-ai` global skill templates currently instruct users to run `sh scripts/install_skills.sh`.

## Exclusions

- No changes to installer flags, agent target paths, conflict handling, or marker (`<!-- managed-by: projectsetup/scripts/install_skills.sh -->`).
- No changes to `scripts/install_skills.ps1`, `scripts/configure_ollama_models.sh`, or `scripts/ask_local_llm.py`.
- `sh scripts/install_skills.sh` remains supported for backwards compatibility.

## Stories

### US-01 — Run `scripts/install_skills.sh` directly without `sh`

**Statement:** As a Linux/macOS user, I want `scripts/install_skills.sh` to be directly executable by path, so that running `./scripts/install_skills.sh` or dragging its path into a terminal works without prefixing `sh`.

**Status:** complete. **Dependencies:** none.

| Criterion | Acceptance condition | Verification |
| --- | --- | --- |
| US-01 / AC-01 | Given the repository checkout, `scripts/install_skills.sh` has executable permissions (`100755` in Git, owner execute bit set on disk), and running it directly (`[str(SCRIPT), "--dry-run"]`, without `sh`) exits `0`. | Automated test + `git ls-files -s` |
| US-01 / AC-02 | Given an agent config folder exists (e.g., `$HOME/.claude`), when `scripts/install_skills.sh` is executed directly by its absolute path from another working directory (such as `scripts/` or a temp directory), then `REPO_DIR` resolves to the repository root, the rendered `SKILL.md` files are installed, and the exit code is `0`. | Automated test |
| US-01 / AC-03 | Given `--help` is passed directly to `scripts/install_skills.sh`, then stdout prints `Usage: ./scripts/install_skills.sh [--dry-run] [--uninstall]` and exits `0`; given an unknown option, stderr prints the error and that usage line and exits `2`. | Automated test |
| US-01 / AC-04 | `README.md`, `.agents/global-skills/pumba-projectsetup/SKILL.md`, and `.agents/global-skills/pumba-projectsetup-ai/SKILL.md` document direct execution (`./scripts/install_skills.sh` / `<new folder>/scripts/install_skills.sh`) instead of requiring `sh`. | Structural readback |

## Verification mapping

Tests live in `tests/test_install_skills.py`, run with `pytest tests/ -q -p no:cacheprovider` (via the available Python/pytest runner).

| Story / criterion or change-related regression risk | Test file and test name, or reproducible manual procedure | Observed result and evidence |
| --- | --- | --- |
| US-01 / AC-01 | `tests/test_install_skills.py::test_script_has_owner_execute_bit`, `tests/test_install_skills.py::test_direct_execution_dry_run`, and `git ls-files -s scripts/install_skills.sh` | RED: `AssertionError: assert False is True` (`st_mode=0100664`) and `PermissionError: [Errno 13] Permission denied`. GREEN: passed (`26 passed in 10.83s`); `scripts/install_skills.sh` tracked as `100755` (`-rwxrwxr-x+`). |
| US-01 / AC-02 | `tests/test_install_skills.py::test_direct_execution_from_other_cwd_installs_skills` and manual `(cd scripts && '/run/media/ronald/DataBases/Proyects/Personal/projectsetup/scripts/install_skills.sh' --dry-run)` | RED: `PermissionError: [Errno 13] Permission denied`. GREEN: passed; direct absolute-path dry-run from `scripts/` resolved `Source: /run/media/ronald/DataBases/Proyects/Personal/projectsetup` and exited `0`. |
| US-01 / AC-03 | `tests/test_install_skills.py::test_direct_execution_help_and_unknown_option_usage` | RED: `PermissionError: [Errno 13] Permission denied`. GREEN: passed (`--help` exits `0` with `Usage: ./scripts/install_skills.sh [--dry-run] [--uninstall]`; unknown option exits `2` with error + usage on stderr). |
| US-01 / AC-04 | Structural readback of `README.md`, `.agents/global-skills/pumba-projectsetup/SKILL.md`, and `.agents/global-skills/pumba-projectsetup-ai/SKILL.md` | Passed: `README.md:37` shows `./scripts/install_skills.sh`; `pumba-projectsetup/SKILL.md:34` and `pumba-projectsetup-ai/SKILL.md:39` show `<new folder>/scripts/install_skills.sh`. |
| Regression: `sh scripts/install_skills.sh` still works | Existing 4 tests in `tests/test_install_skills.py` plus full suite (`tests/test_ask_local_llm.py`, `tests/test_install_skills_ps1.py`) | Passed: `uv run --with pytest pytest tests/ -v -p no:cacheprovider` -> `26 passed in 10.83s`. |

## Log

- L1 (2026-12-07): "Tengo un problema de permisos para ejecutar mi proyecto con el script install_skills.sh , me esta pidiendo permisos de sudo y no tiene sentido" / screenshot showing `bash: /run/media/ronald/DataBases/Proyects/Personal/projectsetup/scripts/install_skills.sh: Permission denied` / "No queiro tener que ahcer sh "
- L2 (2026-12-07): Verified reference repo `/run/media/ronald/DataBases/Proyects/Personal/VoiceFlipSkills/scripts/install_skills.sh` (`100755`, `-rwxrwxr-x+`). User approved backlog ("Si lo apruebo demosle"). Code and tests written via `pumbastudio` (LM Studio), reviewed and verified via `uv run --with pytest pytest tests/ -v -p no:cacheprovider`.
