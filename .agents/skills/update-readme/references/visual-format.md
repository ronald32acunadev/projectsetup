# README Visual Format

House style for every README written by [`update-readme`](../SKILL.md). It sits on top of the archetype blueprint in [`archetypes-and-checklists.md`](./archetypes-and-checklists.md): the blueprint decides which sections exist, this file decides how they look.

Everything here must render on GitHub. GitHub strips `<style>`, `style=""`, and classes, so never rely on CSS.

## 1. Layout (in order)

1. **Top anchor** on line 1: `<a id="top"></a>` (required whenever sections include back-to-top links).
2. **Centered hero** inside `<div align="center">`:
   - App or brand icon (prefer a transparent-background mark when tracked, see §2), `width="104"` (never above `120`).
   - Separate wordmark below (`<br />` + `<img src="..." alt="..." width="240" />`) when the repository tracks one (or when the user explicitly asks to create brand SVGs).
   - `# <Project name>` as the only H1. When a tracked heading-accent SVG exists (§2), prefix the title with `<img src="..." alt="" width="34" /> ` (always include a space before the text).
   - One-line bold tagline (target ~80–95 characters, strictly under 120, so it sits cleanly on one line on GitHub without a single-word orphan wrap).
   - `<p>` row of **4 harmonious `for-the-badge` shields.io badges** (provable facts only, see §4) on one line.
   - `<p>` single quick-navigation bar linking 4–6 key sections (plus optional tracked homepage or companion language link like `Español`/`English` so the hero stays tight at two `<p>` rows) with `<a href="#..."><strong>Label</strong></a>` separated by `&bull;`.
3. **Lead + Top-Fold Alert**: two or three sentences directly after `</div>` (what it does, who it helps, and the core problem it solves), followed immediately by the README's primary GitHub alert (`> [!IMPORTANT]` or `> [!NOTE]`) before the first divider when an operational or scope caveat exists.
4. **Section dividers**: before each H2, insert a centered mini transparent icon divider when a tracked mark exists: `<div align="center"><img src="<mark-path>" width="28" alt="" /></div>`. Avoid opaque dark square boxes as tiny `28px` dividers when a transparent vector mark is available; when no icon is tracked, rely on clean heading spacing rather than `<hr>` clutter.
5. **Contents**: anchored list of every H2 section (required when the README is 100 lines or longer).
6. **Sections** from the archetype blueprint:
   - Prefix H2 (`width="28"`), H3 (`width="22"`), and H4 (`width="18"`) with the tracked heading-accent SVG plus a single space (`alt=""`) when one exists in the repository. Only use leading emojis if the existing README already uses them and no heading SVG is tracked.
   - End each major H2 section (except Contents and the final section) with a right-aligned back-to-top link: `<div align="right"><a href="#top">Back to top</a></div>` (localize the label in companion READMEs, e.g., `Volver arriba`).
   - Include **at least one Mermaid diagram** for the main workflow, architecture, or data flow. Prefer `flowchart LR` or `flowchart TD`; keep it under about 12 nodes.
7. **Centered footer mark** (only when a tracked icon exists):

   ```html
   <div align="center">

   <img src="<icon-path>" width="44" alt="" />

   </div>
   ```

## 2. Logo and brand asset detection

Brand images exist only when the repository tracks them. Check, in order, and use the matches found:

```bash
git ls-files | grep -iE '(^|/)(logo|icon|brand|wordmark|heading)[^/]*\.(svg|png|webp)$'
```

Then check the stack's standard icon locations: `public/favicon.svg`, `assets/icon.png`, `build/icon.png`, `electron/icon.png`, `src-tauri/icons/`, `android/app/src/main/res/mipmap-*/ic_launcher.png`, `ios/Runner/Assets.xcassets/AppIcon.appiconset/`.

- **Primary icon**: prefer SVG, then the largest PNG. Used in the hero (`width="104"`), mini section dividers (`width="28"`), and footer mark (`width="44"`).
- **Wordmark** (optional): use only if a separate wordmark image is tracked alongside the icon (`width="240"`). When creating an SVG wordmark on user request, crop its `viewBox` snugly so the letters + accent fill ~85–90% of the width (no wide empty side margins that make it render undersized).
- **Heading accent SVG** (house motif): use the **`>_` / `>_•` terminal-prompt SVG** (`viewBox="0 0 36 22"`, `stroke-width="3.6"`, rounded caps) recolored to the repository's tracked brand colors (chevron `>` in primary, underscore `_` in secondary, optional dot `•` in a third brand accent when present) so headings stay consistent across repositories (`projectsetup`, `VoiceFlipSkills`, `llmtuner`, etc.). Always set `alt=""`, keep tight `viewBox` bounds with no trailing blank space, and put a single space before the heading text:

  ```xml
  <svg xmlns="http://www.w3.org/2000/svg" width="36" height="22" viewBox="0 0 36 22" role="img" aria-hidden="true">
    <path d="M3 4l8 7-8 7" fill="none" stroke="#<primary>" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M15 18h10" fill="none" stroke="#<secondary>" stroke-width="3.6" stroke-linecap="round"/>
    <circle cx="31" cy="7" r="3" fill="#<accent>"/>
  </svg>
  ```

  Omit `<circle .../>` when the project uses a two-color palette (for example, `>_` in `projectsetup`).
- When separate light and dark logos exist, use `<picture>` with `prefers-color-scheme` sources.
- **Never** invent off-brand colors or link external logos. Create derived brand SVGs (`*-heading.svg`, transparent `*-mark.svg`, `*-wordmark.svg`) strictly from the repository's tracked icon and theme colors only when requested or approved by the user; otherwise omit missing assets cleanly (plain text headings, no icon dividers, no footer mark).

## 3. Color detection

Project colors come only from tracked theme files:

| Stack | Where to read |
| :--- | :--- |
| CSS / web | `:root` custom properties (`--primary`, `--accent`, `--brand-*`, `--surface`, `--bg`) |
| Tailwind | `theme.extend.colors` in `tailwind.config.*`, or `@theme` in CSS (v4) |
| Flutter | `ColorScheme` / `ThemeData` seeds (`seedColor`, `primary`, `secondary`) |
| Design tokens | `tokens.json`, `*.tokens.json` |
| Electron / desktop | the app's main stylesheet or theme module |

Take at most three colors: **primary**, **secondary/accent**, and an elevated **dark slate label color** (`1F2937` by default so badge labels stay clearly visible against GitHub Dark `#0D1117`; never use near-black page-background tokens like `#090E15` or `#0F1722` for `labelColor`). Prefer the project's **vibrant** brand colors (from dark-theme CSS tokens or brand SVGs) with readable white-text contrast over muted light-theme variants. **Never** invent brand colors outside tracked files. No tracked palette means neutral defaults below.

## 4. Applying colors and badges

Colors reach the README only through GitHub-safe channels:

- **Static badges** (shields.io, `for-the-badge` style) wrapped in `<p>...</p>` with descriptive `alt` text:

  ```html
  <img src="https://img.shields.io/badge/<label>-<message>-<primary-or-accent>?style=for-the-badge&labelColor=1F2937" alt="<descriptive alt>" />
  ```

  Aim for **4 balanced badges** alternating the vibrant primary and secondary brand colors (for example: runtime, version/count, engines/agents, and a single-pill platforms badge like `macOS · Linux · Windows`; use neutral `4B5563` when no brand colors exist). Avoid mixing a default green CI badge into the hero row when it breaks the 2-color visual rhythm—link the CI workflow cleanly inside Development & Testing instead. Wrap clickable badges in `<a href="...">...</a>` pointing to relative files (`package.json`, `LICENSE`, or section anchors). Include only proven facts.
- **Mermaid**, with the project palette:

  ```mermaid
  %%{init: {"theme": "base", "themeVariables": {"primaryColor": "#<primary>", "primaryTextColor": "#ffffff", "primaryBorderColor": "#<primary>", "lineColor": "#<accent>"}}}%%
  flowchart LR
    A["Step"] --> B["Step"]
  ```

  Without tracked project colors, omit the `init` line so GitHub uses its own light and dark themes.

## 5. Readability elements

| Element | Use for | Syntax |
| :--- | :--- | :--- |
| Alerts | One or two per README, never two in a row (GitHub Docs guidance) | `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]` |
| Collapsible | Long references (full flag lists, env vars, config dumps) | `<details><summary>Title</summary>` … `</details>` |
| Tables | Flags, env vars, profiles, files, and **Troubleshooting (`Symptom \| Cause \| Resolution`)** | GFM tables |
| Code blocks | Every command; always with a language tag | ` ```bash `, ` ```json `, ` ```mermaid ` |

Leave a blank line after `<summary>…</summary>` and before `</details>`, or GitHub will not render the Markdown inside.

## 6. Checks before finishing

- `<a id="top"></a>` is present on line 1 whenever `Back to top` links are used, and every back-to-top link uses `#top`.
- Tagline sits cleanly on one line (~80–95 characters, strictly under 120) with no single-word orphan wrap on GitHub.
- Static badges use `style=for-the-badge&labelColor=1F2937` (elevated contrast on GitHub Dark) with alternating vibrant primary/secondary tracked colors.
- Every heading-accent `<img>` uses tight `viewBox` bounds (no trailing empty margin), `alt=""`, and a space before the heading text; any SVG wordmark fills ~85–90% of `width="240"`; every content image and badge has descriptive `alt` text.
- Every fenced code block has a language tag.
- Every relative link and image path exists; every TOC and hero quick-nav anchor matches an exact heading slug.
- Every logo, wordmark, heading SVG, and brand color comes from tracked files (or user-approved SVGs derived from them), or is omitted per §2–§3.
- Each Mermaid block parses (`npx -y @mermaid-js/mermaid-cli -i README.md -o <scratch>/out.md` when available; otherwise report it as manual-only).
