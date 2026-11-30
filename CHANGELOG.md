# Changelog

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
