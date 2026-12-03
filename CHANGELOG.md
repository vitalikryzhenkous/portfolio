# Changelog

## v3.0.0 — 2026-12-03

One set of facts for the site and the CV PDFs. PR #43.

### Changed
- 9+ years everywhere; site title "Full-Stack Engineer · Applied AI".
- Skills regrouped (AI & LLM, Frontend, Backend, Delivery, Testing, Diagnostics), same text on Stack, CV and PDFs.
- Experience: new and updated Creatio bullets, DataArt rewritten, "Product features" renamed to "Platform & product".
- Home: new intro, "Most recent role", shorter Selected work and certifications.
- Stack: "Professional experience", one line per project. Platform case has one name across pages.
- `root-site/llms.txt` brought in line (published separately).
- `forbidden.sh`: bans "8+ years" instead of "9+ years". This release is also the first deploy of #38.

### Added
- Frontend CV (third PDF) and "Available now" on the home page.
- Work: "Other projects" list.
- `build-cv.py` fails unless every PDF is exactly 2 pages and no group heading ends a page.

### Removed
- "Learning next", the agent-memory card and the private-projects line on the home page.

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
