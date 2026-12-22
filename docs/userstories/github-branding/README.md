# GitHub repository branding

Approved. Execution mode: all stories. Target: ronald32acunadev/projectsetup.

## US-01 — Recognize the project on GitHub

**Complete.** As a visitor, I want to recognize the project by its supplied boar logo and understand its purpose when opening or sharing the repository.

Dependencies: approved GitHub session with repository settings access and the supplied 2048 × 2048 JPEG. Excludes account avatar, repository rename and merge.

- **US-01 / AC-01:** When the README is rendered on the proposed branch, the supplied logo appears centered above the existing title without distortion, with alt text and a repository-relative path. Publish via a separate branch and PR.
- **US-01 / AC-02:** When the repository social preview is saved, the full icon is visible on a matching dark background in a 1280 × 640 image under 1 MB. Keep the original intact. Report any upload restrictions.
- **US-01 / AC-03:** When viewing About, the previously proposed English description and twelve topics reflect the project; preserve unrelated topics and website settings.

## Verification

Documentation and settings only; no executable tests required.

| Criterion | Manual procedure | Result |
| --- | --- | --- |
| US-01 / AC-01 | Open the PR README, check the asset, title, alt text and proportions. | Local header verified: 480 × 480 JPEG displayed at 120 px above the H1. GitHub rendered HTML confirmed the centered logo, alt text and title on PR #8; remote and local asset hashes match. |
| US-01 / AC-02 | Inspect dimensions and bytes, then reload GitHub settings and verify the saved preview. | 1280 × 640 JPEG, 32,398 bytes. Passed: reloaded GitHub settings and confirmed the saved preview shows the full centered icon without cropping. |
| US-01 / AC-03 | Compare repository metadata before and after against the approved proposal. | Passed: existing description matched, all 12 topics saved and verified, homepage unchanged. |
