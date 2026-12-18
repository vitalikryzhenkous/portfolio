# Changelog

## v4.0.0 — 2026-12-18

How I work becomes the interview walkthrough; case studies folded in. PR #45.

### Changed
- How I work rewritten for the current agent engine: problem and constraints, system and closed task loop diagrams,
  three decisions (instead of / why / gave up / evidence), requirements and "done" gates with a real order and agent PR,
  one task (7 steps, 4 scenarios), rights of 5 roles, logs and the first script retro, patterns (SDD, GSD, BMAD, evaluator,
  merge queue, HITL), product connection diagram, history v1–v4, evidence and cost, open risks, likely questions.
- Navigation: How I work and CV. Home card and lead point to the engine; jev stays as a deep dive from Home.

### Removed
- Pages: work index, platform, uptime, babyloop, stack (redirects in `astro.config.mjs`); Replay component.

## v2.1.0 — 2026-11-30

Fact fixes; no sections added or removed. Spec: `docs/site-v2-to-v2.1.md`, audit: `docs/audit/2026-11-30.md`, PR #41.

### Changed
- How I work: pipeline, rules and "What runs today" brought in line with the current setup (task selection, risk-tiered checks,
  session logging, merge rules, local models, records, backup); Stream Deck line removed.
- Home: agent platform, prompt-kit, job-radar and agent-memory cards corrected; agent-memory marked Paused with measured results;
  "Also built privately".
- Case studies: platform (tablet, Stream Deck, summary), Uptime (screens), jev (documented misses); work index without the graph line;
  stack without Stream Deck+.
- Link previews: how-i-work kicker; home and CV images rebuilt to match `og.json` (stale since v2).

### Added
- `scripts/og-fresh.py` (`npm run og:check`, CI Guard): fails when a link-preview image is older than its `og.json` entry.

### Not changed
- Snapshot-dated numbers (OSS counts re-checked, unchanged), certifications, "Learning next".
