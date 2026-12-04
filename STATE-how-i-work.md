# STATE — How I work v2

Branch: `how-i-work-v2` from `main` c859bff. Work only through one PR; the owner merges.
Inputs (owner's, kept out of the repo): task file, mockup (content and order only), inventory snapshot 2026-12-04 13:40 UTC.
Log: `logs/how-i-work.jsonl` (gitignored by the repo's `.gitignore`, kept locally).

## Definition of done (from the task)
- [x] `npm run build` passes locally; CI: checked on the PR
- [x] one PR with screenshots: light and dark, 1280 and 390, a scenario mid-run
- [x] PR description: numbers table, owner questions, what from the mockup was not done and why
- [x] every step below closed or marked with a reason
- [x] nothing merged

## Steps
| # | Step | Model | Status |
|---|---|---|---|
| 0 | Read site, list reuse | Haiku (read), Sonnet (list) | done |
| 1 | Check every mockup number against the inventory | Sonnet | done: table and owner questions in the PR |
| 2 | Build the page | Sonnet | done |
| 3 | Fixes on platform, CV, jev | Sonnet | done (+ work/index card, platform verifier input; PDFs rebuilt) |
| 4 | Checks: build, forbidden.sh, a11y, screenshots | Sonnet | done locally: build 0 errors, forbidden PASS, a11y 21/21, mid-run axe in both themes; CI: see PR |
| 5 | Review in a clean context | Opus | done: STOP (failure count off by one) → fixed; should-fix and nits applied |
| 6 | Open PR, not merged | — | done when the PR is open; merge is the owner's |

## Step 0 result: reuse
Take as is:
- `Base.astro` layout (`wide`), nav, skip link, theme toggle; theme = `data-theme` on `<html>` plus `prefers-color-scheme`.
- Colour tokens from `global.css`: `--bg --surface --fg --muted --line --accent`; focus outline from `global.css`.
- `details.more` pattern for the "For engineers" blocks (style copied, it is scoped to `Case.astro`).
- Fact tile pattern `ul.facts > li > .fv + .fl` (from `Case.astro`, scoped there: same markup, styles repeated on the page).
- `.btn` / `.btn-primary` CTA pattern and `profile.links.booking` with `data-track` (from `index.astro`).
- Inline SVG with `role="img"` + text description pattern (from `Dumbbell.astro`; `JevPipeline` is an `<ol>`, not an SVG).
- Scripts: bundled `<script>` in the page (Astro hoists it as a module), like `Base.astro`; no islands, no dependencies.

New (page-scoped, in `how-i-work.astro`, named by meaning):
- step row + step panel + scenario runner (one small vanilla script);
- architecture diagram (one inline SVG, 5 blocks, 6 arrows, text list under it);
- permission matrix (table) and four rule cards;
- version switcher (three articles, buttons built by the script);
- failures-by-period bars and rulebook growth rows;
- icon set (inline SVG, one stroke style).
Without JS: all 7 steps, all 3 versions and the 3 scenarios are visible as lists.

Not reused: `Replay.tsx` (React island, platform only), `JevPipeline` (jev-specific data), `Dumbbell` (one shared scale; 4→19 and 40→158 do not fit one axis).

## Notes
- Shell on the owner's machine was not available; work done in a cloud clone of the public repo; private repos read through the connected `apps` folder (read-only staging). Recount commands from the inventory that need `gh` on private repos or node logs were not rerun.
