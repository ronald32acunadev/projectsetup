# Hybrid Pumba skills

Design: hybrid activation selected. Backlog: approved. Execution mode: all stories.
Story and QA record. Delivery log: [hybrid skills](../../../odd/tasks/hybrid-skills.md).

## Design and boundaries

Keep the three global skills and add four focused skills, not a standalone CLI.
Manual-only use is predictable but requires remembering names. Automatic-only
selection depends on the client. Hybrid activation keeps explicit commands and
adds intent descriptions for clients that support discovery. Selection is not
authorization. An ambiguous request must not silently change the provider mode.

Keep shared policy in AGENTS.md and its required identical mirror. Keep triggers
and exceptions in the corresponding skill. Preserve project-local precedence,
approval gates, existing installer targets and ownership checks. During this
work use hosted-only delegation. Do not install into real profiles, change
remote settings, push, merge, tag or publish as part of this backlog.

Follow [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
for focused changes and [GitHub releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
for the tag/release distinction. Automated checks do not enforce branch protection by themselves.

## Stories

### US-01 — Predictable skill selection

As a developer, I want explicit commands and intent-based selection so that I can
use the right workflow without repeating shared rules. Dependencies: none. Status: blocked (client activation proof pending).

- US-01 / AC-01: Given an explicit setup command or a clear equivalent request, the matching skill identifies local-first or hosted-only mode. Hosted-only keeps tests with the planner and never invokes local providers. An ambiguous prompt does not switch modes.
- US-01 / AC-02: Given a README request, the wrapper routes to the existing README skill rather than starting setup. Shared policy is referenced, not independently maintained in each wrapper.

### US-02 — Installation diagnosis

As a user, I want to identify a broken installation without changing it. Depends on US-01. Status: blocked (client activation proof pending).

- US-02 / AC-01: Given /pumba-doctor or a setup diagnosis request, report the central path, missing or present skill files and relevant tool availability with a corrective step for each failure. Distinguish unavailable checks from successful checks. Do not install, reveal secrets or probe local models in hosted-only mode.

### US-03 — Git guidance

As a contributor, I want a safe next Git step so that unrelated changes stay separate. Depends on US-01. Status: blocked (client activation proof pending).

- US-03 / AC-01: Given /pumba-git or a branch or PR preparation request, identify the branch and pending files, propose focused Conventional Commits and PR checks, and flag unrelated work on protected branches without staging or publishing it.

### US-04 — Review findings

As a maintainer, I want evidence-based review before accepting changes. Depends on US-01. Status: blocked (client activation proof pending).

- US-04 / AC-01: Given /pumba-review or a change review request, inspect quality, architecture and security. Report supported findings with location, impact and suggested correction, distinguish missing checks and avoid editing files or inventing defects.

### US-05 — Release preparation

As a maintainer, I want a version and changelog proposal so that consumers can assess compatibility. Depends on US-03. Status: blocked (client activation proof pending).

- US-05 / AC-01: Given /pumba-release or a release preparation request, compare changes with the last applicable tag, explain compatibility and propose a semantic version and changelog. If no baseline exists, say so rather than inventing history. Do not create tags or publish.

### US-06 — Consistent installation

As a user, I want the same seven skills on supported shell and PowerShell targets. Depends on US-01–05. Status: complete.

- US-06 / AC-01: Given a supported temporary profile, each installer renders all seven skills with the correct central path. Repeating installation leaves matching files unchanged.
- US-06 / AC-02: Given dry-run, conflicts or uninstall, both installers preserve unmanaged content, report conflicts with the existing nonzero status and remove only managed skills on uninstall. Dry-run writes no profile changes.

### US-07 — Repository checks

As a contributor, I want automated checks to catch broken skills and rule drift before merging. Depends on US-06. Status: blocked (remote PR proof pending).

- US-07 / AC-01: Given a pull request, GitHub Actions runs the Python tests including shell and PowerShell installer coverage on compatible runners. Missing required shell coverage must not count as success.
- US-07 / AC-02: Given a mismatched rules mirror, missing skill template or invalid skill name or trigger metadata, the checks fail with the offending path. The intact repository passes.
- US-07 / AC-03: Given a test run, Python bytecode and cache directories are ignored and no bytecode remains tracked. Leave unrelated pending work untouched.

### US-08 — Usage guide

As a user, I want a practical walkthrough so that I can install, choose and update skills confidently. Depends on US-06–07. Status: complete.

- US-08 / AC-01: Starting from a clean profile, the English README explains installation, verification, manual and contextual use, limitations, updates and removal. Examples cover starting a project, a feature, a bug fix, review and release preparation. Provide a Spanish walkthrough in chat after implementation.

## Verification mapping

For skill instructions use isolated prompt comparisons before and after changes;
record the client and actual selection separately from static metadata checks.
For executable changes use failing then passing committed tests with
`python3 -m pytest tests/ -q -p no:cacheprovider`. Names below are planned;
record actual names and evidence at execution. Passive guidance uses manual checks.

| Criterion | Test or reproducible procedure | Result |
| --- | --- | --- |
| US-01 / AC-01, AC-02 | Compare both setup commands, “use hosted models only”, “use local models first”, “help with setup” and “update my README” in fresh sessions. Check routing, provider restrictions and shared references. | Manual Codex comparison passed: explicit and clear modes separated, ambiguous help retained mode, README routed without setup. |
| US-02 / AC-01 | Run command and “diagnose my setup” with a valid temporary profile and a missing central file; compare reports, file snapshots and provider calls. | Manual: baseline 3 vs 7 rendered; missing setup.md identified without provider calls. |
| US-03 / AC-01 | Compare command and “prepare my PR” on dirty main and a clean feature branch in a disposable repo. Inspect suggested scope and unchanged index and refs. | Manual: dirty main flagged; clean feature distinguished; no staging. |
| US-04 / AC-01 | Compare command and “review this diff” on a clean fixture and one exposing a dummy credential; verify location and impact without echoing the value, and unchanged files. | Manual: dummy assignment at api:2 redacted; empty diff not treated as a pass. |
| US-05 / AC-01 | Compare command and “prepare a release” on untagged history and a stable tagged fixture with a breaking change. Inspect baseline, major bump rationale, changelog and unchanged refs. | Manual: v1.0.0 breaking fixture suggested 2.0.0; untagged baseline unknown. No tags changed. |
| US-06 / AC-01, AC-02 | tests/test_install_skills.py: test_all_skills_install_and_repeat, test_managed_skill_lifecycle. tests/test_install_skills_ps1.py: test_ps1_install_renders_all_skills, test_ps1_rerun_reports_unchanged, test_ps1_unmanaged_skill_folder_is_conflict, test_ps1_dry_run_changes_nothing, test_ps1_uninstall_removes_managed_skills, test_ps1_uninstall_keeps_folder_with_other_files. | Both initially missing pumba-doctor. 23 installer checks passed. Independent repeat installs identical across all four simulated targets. |
| US-07 / AC-01 | Inspect workflow triggers and runner prerequisites; run suite locally. Record actual CI jobs and skips on an authorized PR; otherwise mark remote proof pending. | Local: 30 passed, zero skips (Python 3.12, PowerShell 7.7.1, sh). PR not authorized; remote check pending. |
| US-07 / AC-02 | tests/test_skill_contracts.py: test_rules_mirror, test_skill_metadata, test_invalid_description_escape, test_parenthesized_command_requires_exact_name. Check intact inputs and deliberately altered temporary copies for path-specific failures. | Passed: four isolated mutations failed with the offending path. R3-1: malformed YAML escape accepted before fix, rejected with path after fix. R3-1-REG-1: parenthesized command failed before the fix, now accepted; longer command rejected. 32 passed, no skips. |
| US-07 / AC-03 | Check git ls-files for tracked bytecode and git check-ignore on sample cache paths after pytest. | Passed: zero tracked pyc files; bytecode and test caches ignored. |
| US-08 / AC-01 | Follow documented steps in disposable profiles, compare all seven commands and paths with templates, check links and deliver Spanish examples. | README links and seven commands checked. Both previews, installs, repeats and removals reported seven skills per temporary Codex profile; zero files remained. Spanish examples supplied in chat. |

US-01–05: independent Codex prompt walkthrough on disposable fixtures, not live client discovery. Fresh installed-client activation comparisons remain pending.
