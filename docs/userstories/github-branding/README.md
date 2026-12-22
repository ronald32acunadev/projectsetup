# GitHub repository branding

US-01 approved and complete. US-02 and US-03 approved for joint execution. Target: ronald32acunadev/projectsetup.

## US-01 — Recognize the project on GitHub

**Complete.** As a visitor, I want to recognize the project by its supplied boar logo and understand its purpose when opening or sharing the repository.

Dependencies: approved GitHub session with repository settings access and the supplied 2048 × 2048 JPEG. Excludes account avatar, repository rename and merge.

- **US-01 / AC-01:** When the README is rendered on the proposed branch, the supplied logo appears centered above the existing title without distortion, with alt text and a repository-relative path. Publish via a separate branch and PR.
- **US-01 / AC-02:** When the repository social preview is saved, the full icon is visible on a matching dark background in a 1280 × 640 image under 1 MB. Keep the original intact. Report any upload restrictions.
- **US-01 / AC-03:** When viewing About, the previously proposed English description and twelve topics reflect the project; preserve unrelated topics and website settings.

## Pumba color revision

Shared palette: orange `#F76F15` for primary headings, amber `#FFAD53` for accents, light gray `#D1D5DB` for secondary labels and off-white `#F9FAFB` for emphasis. Use only where legible; do not force black text or change the original logo.

### US-02 — Recognize skill responses

**Complete.** As an agent user, I want consistent visual cues in responses from all seven Pumba skills so I can quickly distinguish results and next steps.

- **US-02 / AC-01:** When a skill responds in a client with verified color support, apply the palette to its response hierarchy without altering its required content, order, permissions, commands or generated artifacts.
- **US-02 / AC-02:** When color support or contrast is uncertain, use readable native formatting with orange and amber markers, never raw escape codes or visible styling markup. Preserve plain text and machine-readable output where required.

Dependency: rendering is controlled by the client. No client theme changes or installer output changes.

### US-03 — Highlight README titles only

**Complete.** As a reader, I want the title and section headings to reflect the icon while keeping the rest of the README unchanged.

- **US-03 / AC-01:** Apply the approved palette only to headings in the root README using GitHub-compatible heading badges or accents. Retain readable heading text in light and dark themes, heading levels, the existing logo and link targets.
- **US-03 / AC-02:** Prose, tables, command examples, skill names in body text, diagrams and all non-heading content remain unchanged.

Dependency: existing README header from US-01. Independent of US-02.

## Verification

Documentation, prompts and settings only. Use structural checks and existing skill contract tests; no executable behavior changes planned.

| Criterion | Manual procedure | Result |
| --- | --- | --- |
| US-01 / AC-01 | Open the PR README, check the asset, title, alt text and proportions. | Local header verified: 480 × 480 JPEG displayed at 120 px above the H1. GitHub rendered HTML confirmed the centered logo, alt text and title on PR #8; remote and local asset hashes match. |
| US-01 / AC-02 | Inspect dimensions and bytes, then reload GitHub settings and verify the saved preview. | 1280 × 640 JPEG, 32,398 bytes. Passed: reloaded GitHub settings and confirmed the saved preview shows the full centered icon without cropping. |
| US-01 / AC-03 | Compare repository metadata before and after against the approved proposal. | Passed: existing description matched, all 12 topics saved and verified, homepage unchanged. |
| US-02 / AC-01–02 | Render all seven templates in isolated profiles; run the existing installer and skill contract suites. Walk through a color-capable response, Markdown-only response and plain output. Verify exact command text and unchanged skill-specific requirements. Distinguish simulated from observed client output. | Passed: 34 focused tests; all seven isolated installations resolve the shared guide. Manual walkthrough: native result and action colors, Markdown markers outside commands, unchanged plain output. Client rendering simulated, not live-tested. |
| US-03 / AC-01–02 | Compare heading levels and link targets with the baseline, follow contents links, inspect light and dark renders, and diff non-heading lines for equality. | Passed locally: 18 headings and 11 internal links preserved. Removing the accents restores the exact original bytes. Inspected light and dark samples; live GitHub rendering not tested. |
