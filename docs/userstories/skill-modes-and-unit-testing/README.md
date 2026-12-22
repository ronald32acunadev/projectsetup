# Skill modes and language-aware unit testing

Approval: granted. Execution mode: all stories.
Branch: `feature/skill-modes-and-unit-testing`. All three stories are independent.

## US-01 — Choose a coding mode by name

**Complete.** As a developer, I want the command to identify the provider policy so I can select the intended mode without knowing the template name.

- **US-01 / AC-01:** On a fresh install, both shell and PowerShell installers expose `/pumba-local-first` (formerly `/pumba-projectsetup`) and `/pumba-hosted-only` (formerly `/pumba-projectsetup-ai`). Directories, metadata, triggers, active references and usage examples agree. Provider fallback and test authorship stay unchanged.
- **US-01 / AC-02:** On upgrade, replace the corresponding managed legacy entry only after its replacement succeeds. Preserve unrelated files and unmanaged entries; report conflicts without overwriting them. A blocked replacement leaves the previous command intact.
- **US-01 / AC-03:** Dry runs report intended actions without writes. Reinstalling does not duplicate commands. Uninstall handles both generations of managed commands without removing user files. The other five skills retain their existing behavior.

Scope: proposed public names only. Keep the repository name, ownership marker, path substitutions and historical backlogs. Verify in isolated agent homes, not the user's installation.

## US-02 — Research unit tests for the target stack

**Complete.** As a developer, I want the agent to research the language and test framework of the code being changed so that unit tests fit the project rather than the template.

- **US-02 / AC-01:** Before writing or requesting unit tests in either mode, identify the target module's language, runtime, framework, versions and test command from project evidence. In mixed projects repeat per affected stack. Preserve existing cross-language integration checks rather than treating them as unit tests.
- **US-02 / AC-02:** Consult version-matched official guidance via the existing documentation cache, Context7 or primary sources. Record sources and applicable practices for discovery, isolation, assertions and edge cases in the testing brief. Apply them to acceptance checks and any delegated test request. Preserve the existing runner and QA contract.
- **US-02 / AC-03:** When evidence is missing or conflicting, report what is unverified, never invent a version or silently add a framework. Ask only if the choice affects implementation.

Scope: shared agent instructions, synchronized rule copy, testing guidance and active documentation. No new test framework or fixed language catalog.

## US-03 — Preserve reusable documentation in Git

**Complete.** As a developer, I want to version project references in `.context/` so I can recover them after reinstalling my computer.

- **US-03 / AC-01:** When creating or updating project documentation, neither setup mode adds an ignore rule for `.context/`. The canonical rules, mirror and README describe the files as eligible for version control, not ignored by default.
- **US-03 / AC-02:** When a project already excludes these files, report the conflict without silently changing user rules. Explain that recovery requires committing the references and keeping a copy of the repository outside the disk being formatted.

Scope: guidance only. No automatic staging, publishing or changes to other repositories.

## Verification

Proposed automated checks below must be committed for executable changes. Run focused tests then `python3 -m pytest tests/ -q -p no:cacheprovider`. Record unavailable PowerShell checks as blocked, not passed.

| Criterion | Check and expected evidence | Result |
| --- | --- | --- |
| US-01 / AC-01 | `tests/test_skill_contracts.py::test_skill_metadata` and `test_mode_contracts`: compare names, activation and provider rules with installed output and active docs. | Passed: metadata and mode contracts, including active guides. |
| US-01 / AC-01–03 | In `tests/test_mode_migration.py`, run both installers through `test_mode_lifecycle`, `test_legacy_mode_conflict` and `test_failed_replacement_preserves_legacy`. Compare reports, exit codes and file contents across fresh, legacy, conflicting, repeated, simulated and uninstall runs. | Passed: six cases across sh and PowerShell, including forced write failure. |
| US-02 / AC-01–02 | Manual rules-only walkthrough in both modes: use Python/pytest and Go/testing modules in one example. Expect separate runners and sourced recommendations, e.g. [isolated temporary paths](https://docs.pytest.org/en/stable/how-to/tmp_path.html) for file tests and [table-driven subtests](https://go.dev/blog/subtests) for repeated Go cases. Check `cmp AGENTS.md .agents/rules/AGENTS.md` and README consistency. | Passed: separate Python and Go briefs in both modes, matching mirror and README. |
| US-02 / AC-03 | Repeat without a declared runner or reliable version. Expect an explicit evidence gap, no guessed dependency and no installation. | Passed: both modes require evidence gaps and prohibit guessing. |
| US-03 / AC-01–02 | Compare both rule files and read the README. In isolated Git fixtures, check `git check-ignore -v .context/example.md` (exit 1 without exclusions, 0 with an existing rule). Walk through both modes; expect unchanged ignore files and a warning for the excluded case. Confirm a committed sample survives a local clone. | Passed: exits 1 and 0, exclusions unchanged, restored file identical. |

## Observed evidence

- US-01: initial mode and migration checks failed for missing names and legacy handling. After migration, 9 focused checks and 37 suite tests passed. The independent failure probe was then added to both installer variants. Final suite: 39 passed, no skips (Python 3.12.16, pytest 9.2.0, PyYAML 6.0.3, PowerShell 7.7.1 on Linux). No live agent installation was changed.
- US-02 and US-03: instructions only; no executable RED applicable. Manual walkthrough and independent verification confirmed the mappings above. Python/pytest uses isolated temporary paths; Go/testing can use named subtests for repeated cases. Missing versions stay unverified. Git recovery used an isolated local clone.
