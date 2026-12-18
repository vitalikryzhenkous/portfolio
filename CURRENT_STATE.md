# CURRENT_STATE — site-v4 (How I work as the interview walkthrough)

Task (owner, 2026-12-17): bring the site in line with the current agent engine; no extra tabs; case studies folded in;
How I work becomes one clean walkthrough for architects and leads. Previous state (site-v3): git show 06faca3:CURRENT_STATE.md.

## Done in this PR
- How I work rewritten: problem and constraints, one system diagram, three decisions (instead of, why, gave up, evidence),
  requirements and "done" gates with a real order and a real agent PR, one task (7 steps, 4 scenarios), rights of 5 roles,
  logs (with a real log excerpt and the first script retro), patterns (SDD, GSD, BMAD, evaluator, merge queue, HITL),
  portability, history v1–v4, evidence and cost, open risks, likely questions.
- Navigation: How I work, CV. Removed pages: work index, platform, uptime, babyloop, stack (redirects in astro.config.mjs).
  jev stays as a deep dive linked from Home.
- Home card for the engine; llms.txt; og.json and the How I work preview image; a11y test list.

## Left
- After merge and deploy: live check, tag v4.0.0, CHANGELOG.md entry; publish root-site (scripts/publish-root-site.sh) for llms.txt.
- Numbers to recount at release: tokens per merged PR, my median wait time (baseline 82.5 min, Nov).
- CV PDFs still link to removed case pages? Check `scripts/build-cv.py` output before the next CV build.
