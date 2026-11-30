# Site v2 → v2.1 — spec (2026-11-30)

Full claim tables: docs/audit/2026-11-30.md. Source audit: A2 drift reports (haiku, one per sibling repo) + spot checks by the main session; log: docs/log/2026-11-30-site-v2.1.md.
Sibling HEADs: jev 3529f0f · prompt-kit ba35a08 · git-guard b25bb7d · job-radar 06e1e0e · agent-memory 95c6803 ·
flow origin/main 13d662b · agent-wiki 0493a14 · uptime-board c3198b6 · connectiq-watchface-kit dcc2632. All clean, 0 behind.
SSH to the home server timed out during the audit; home-server facts come from repo docs, except those the owner verified on 2026-11-30 (H11 wording, H13 git-guard installed, H16 backup).

## Release level: **v2.1** (fact fixes)
- Why: 29 rows change (H 16, I 5, W 8: stale facts, overclaims, two removed lines), but no section is added, removed or reordered, and the positioning
  ("Full-Stack Engineer · Applied AI", LLM features + own agent platform) stays. "none" is ruled out (there is drift); v3 would need
  new sections (flow, a second machine) or a new headline: those are listed under "Proposed additions", not in this release.
- Snapshot-driven numbers (case studies, OSS counts) stay as they are: each is labelled with its snapshot date and was true on that date.
  OSS counts re-checked today: clio 13 merged / 1 open, clio-knowledge 6 / 1, toolkit 4 / 0 = 23 merged, 2 open → unchanged.
- Rules: text/data only; no tailnet hostnames ("home server", "build machine", "laptop" instead); no company names from applications.

## 1. `/how-i-work/` (src/pages/how-i-work.astro)

| # | where | v2 (live) | v2.1 (final English text) | evidence |
|---|---|---|---|---|
| H1 | lead, l.11-12 | …Risky changes pass an independent verifier and a clean-context reviewer; routine changes skip them. Private data never leaves the tailnet. | …Risky changes pass an independent verifier and a clean-context reviewer; routine changes get a lighter, scripted check. Requests that my LLM router classifies as sensitive are answered by a local model. | agent-wiki conventions/process-tiers.md@2203e03 (L1: `postflight.sh` → Haiku verifier; L2: verifier + second-opinion). "Never leaves the tailnet" is false: Session Log → Notion (hooks/session-end.py@a9be71d), PRs → GitHub, push → ntfy.sh (scripts/notify-agent.sh:35). Local: jev CLAUDE.md@a3c8ec2 |
| H2 | meta description, l.7 | …private data never leaves the tailnet. | …routine changes get a lighter, scripted check. | same as H1 |
| H3 | pipeline 1 | **Task.** Notion Uptime Tasks board; I set priority, the supervisor picks the next task. | **Task.** A Notion task board; I set priority and pick the task of the day; each repo keeps its own queue in CURRENT_STATE.md. | ~/apps/CLAUDE.md = agent-wiki templates/apps-CLAUDE.md@0475b45:32 ("Task of the day comes from Notion `Tasks`"); supervisor/supervisor.conf@dc3c6dd:2 `mode=shadow` (picks nothing); flow commands/brief.sh:33 reads CURRENT_STATE.md (origin/main 13d662b) |
| H4 | pipeline 3 | **Executor.** `/make`: intent → procedure → plan → change. Model picked per risk tier. | unchanged | true: process-tiers.md@2203e03 row "Модель" |
| H5 | pipeline 4 | **Checks.** Risk-tiered: small changes → verify script + CI → auto-merge; system changes → verifier GO/STOP before, PASS/FAIL after, clean-context review before merge. | **Checks.** Risk-tiered: text changes → CI; code changes → check script + a light verifier; system changes → verifier GO/STOP before, PASS/FAIL after, clean-context review before merge. | process-tiers.md@2203e03 rows "preflight", "После работы"; auto-merge of code: false — conventions/permissions.md@478539f:41-42 (merge human-only) |
| H6 | pipeline 5 | **Memory.** Every session logged (metadata only). A weekly job distills decisions/errors into `## Rules`; agent-memory RAG answers "why". | **Memory.** Sessions with commits or PRs are logged to Notion (metadata only). Lessons from errors become rules in my global agent instructions (`## Rules`); I chose plain wiki search over RAG for now. | agent-wiki decisions.md@0493a14:35-38 (draft of `## Rules`, applied to the global CLAUDE.md); hooks/session-end.py@a9be71d (only sessions with commits/PRs); no distill code or timer (`grep -r distill` agent-memory → 0; `systemctl --user list-timers`, `crontab -l` → none); roadmap.md@c04aee8:86 "Wiki вместо RAG" |
| H7 | rule 2 | Two human gates: spec and merge (merge is automatic when CI + checks pass; I review ~every 5th PR or anything critical). | Two human gates on system changes: spec and merge. | templates/apps-CLAUDE.md@0475b45 (gates); permissions.md@478539f:41-42 (merge human-only). Auto-merge clause dropped: no docs-only PR provably merged by the tick — drukolorki docs-only PRs #202, #198, #192 merged 1-3 min after creation, mergedBy = owner account (`gh pr list --json mergedBy`), no tick marker; gh on the home server is the owner's account (permissions.md:44-45). "every 5th PR": not found |
| H8 | rule 3 | Agents commit to branches; merge, admin, secrets — human only. | Agents commit to branches; merge, admin and secrets are human-only by rule. | permissions.md@478539f:41-45 (rule; known gap: not every repo has branch protection → "by rule") |
| H9 | rule 4 | Hooks log metadata, never prompts or file contents. | Hooks log metadata by default, never prompts or file contents. | uptime-board tools/cc_hook.py@2ca5a5a:9,85-90 — opt-in `share_text` logs a reply tail |
| H10 | rule 5 | Nothing is reachable from the internet; all access via Tailscale. | Nothing is exposed to the internet; remote access only via Tailscale (one documented home-network exception for a tablet). | conventions/security.md@478539f S2 + :25 (LAN exception); checks/security/exposure.sh; the site itself says so: src/pages/work/platform.mdx:94 |
| H11 | runs: Machine | M920q, WSL2, one tmux session per project (Claude Code). Laptop is a thin client. Phone via SSH + tmux. | **Machine:** A home server (WSL2) runs agents and services; the laptop is a thin client. | owner wording, 2026-11-30; conventions/machines.md@478539f:5-14 |
| H12 | runs: Control | Stream Deck+ → own deck-server (session per key). | *(line removed)* | roadmap.md@c04aee8:87 "Stream Deck снят", deck-server scheduled for removal; :323 |
| H13 | runs: Guard | git-guard — global git hooks, secret and leak scan on every commit, all repos. | unchanged | owner, 2026-11-30: installed on the home server (global hooksPath). Build machine: install via /make; release condition in DoD (hooks enabled with non-empty terms.txt before merge) |
| H14 | runs: Local models | jev API (OpenAI-compatible router) + Ollama on CPU for sensitive requests. | jev API (OpenAI-compatible router) + Ollama on CPU: a local classifier on every request; sensitive requests are answered locally. | jev CLAUDE.md@a3c8ec2; src/jev/pipeline.py@60fea50; docs/infra.md@5e810f3 (CPU only) |
| H15 | runs: Records | Notion (what & why), GitHub PRs (how), one JSON line per routed request with a canary test. | Notion (what & why), GitHub PRs (how), one JSON line per jev run with a canary test. | src/jev/events.py@60fea50 docstring "one JSON line per `jev` run"; tests/test_events.py@d6e51ae |
| H16 | runs: Backup | nightly restic to a local disk, restore-tested. | **Backup:** nightly restic, integrity-checked; restore tested. | owner, verified on the home server 2026-11-30: restic-backup.timer ran 03:30, 18 snapshots, `restic check` clean |
| H17 | footer | The repositories named here are private. The case studies… | Most repositories named here are private. The case studies… | git-guard is PUBLIC (`gh repo view` → PUBLIC); jev, agent-wiki, agent-memory, uptime-board, flow → PRIVATE |
| H18 | og.json:18 kicker (link preview) | Interactive graph | How I work | graph removed in v2 (e8d72fb). PNG regenerated by `npm run og` (scripts/build-og.py) |
| H19 | public/og/home.png, public/og/cv.png (link previews) | built 2026-11-02 from pre-v2 og.json: "APPLIED AI · FORWARD DEPLOYED ENGINEER" | OG images rebuilt to match og.json, stale since v2 (`npm run og`; home kicker now "FULL-STACK ENGINEER · APPLIED AI") | og.json entries changed in e8d72fb (2026-11-17), PNGs last committed 561af42 (2026-11-02); owner decision 2026-11-30; check `scripts/og-fresh.py` (per-entry; negative test on HEAD fails both), run by `npm run og:check` and CI job Guard (.github/workflows/deploy.yml, next to forbidden.sh) |

## 2. `/` (src/pages/index.astro `work` array, l.24-67)

| # | card | v2 (live) | v2.1 (final English text) | evidence |
|---|---|---|---|---|
| I1 | Agent platform | Executor, independent verifier, clean-context reviewer, supervisor role; small changes skip heavy review. | Executor, independent verifier, clean-context reviewer; small changes get a lighter check. | supervisor `mode=shadow` (supervisor.conf@dc3c6dd:2) — not a working role; process-tiers.md@2203e03 |
| I2 | prompt-kit | Cross-platform Starship prompt with an AI-agent context gauge (tokens left before compact), installed via a Claude Code skill. Open source, v0.2.0. | Starship prompt for bash on Linux/WSL2 and zsh on macOS, with an AI-agent context gauge for Claude Code (context used, tokens left or distance to compact). Open source (MIT), v0.2.0. | README@a79fbe1 (Supported: bash on Linux/WSL2, zsh on macOS; zsh on Linux not run yet; fish/pwsh "not yet"); bin/agent-read.sh@c691504:42-43 (pct default, `tokens`, `compact`); LICENSE@9106b67 MIT; `git tag` → v0.2.0 latest (no GH release). Skill: see Q4 |
| I3 | git-guard | Shared leak-protection layer for all repos: global git hooks, secret and company-name scanning before every commit. | unchanged (owner: installed on the home server, Q3) | as H13; README states it does not stop `--no-verify` |
| I4 | job-radar | Open job scanner for PL/EU developers (Apache-2.0). Privacy-first: stores only the source link and a structured score; job text is deleted after each scan. Source on request. | (Q5 = a) Private job scanner for the Polish market: scores postings against my profile and market rates; a test fails the build if personal files are tracked. | `gh repo view` → `{"licenseInfo":null,"visibility":"PRIVATE"}`; `git ls-files \| grep -ic licen` → 0; raw job text kept in jobs/_pool/…/raw (README.md:94-101 @8794198, scan.py:138-163); no delete code (grep unlink/rmtree → only reply.md, rollback); PL only (config/market.yaml, scan.py:44-45); tests/test_privacy.py (test_personal_files_not_tracked) |
| I5 | agent-memory (src/pages/index.astro:56-59) | tag "In progress"; RAG over project logs and Notion, a weekly distill into CLAUDE.md "## Rules", and evals. | (index.astro:57 `text`, :59 `tag`; see Q10) tag "Paused"; text: Hybrid search (BM25 + embeddings, CLI + MCP) over my agent wiki and repo docs, scored on a 40-question golden set. Result: recall@5 0.39 on the 33 answerable questions against a 0.8 target. A cross-encoder reranker added +0.22 nDCG@5 on my own questions but missed the 3 s CPU budget, and judge agreement was too low (kappa 0.13) to trust the gain. Paused in favour of a curated wiki. | owner text 2026-11-30. agent-memory README@142685a:100 (hybrid 33 → 0.394), :128 (0.8 not reached), :142 (kappa 0.133), :188-189 (rerank +0.224 nDCG@5 owner n=19, CI [0.086, 0.353]; mean 3.13 s > 3 s); evals/runs/paired-diff.txt (owner rerank vs hybrid 0.224); evals/runs/rerank-signal.json; roadmap.md@c04aee8:86 (wiki instead of RAG). Rejected v2.1 draft "plain wiki search is enough": unsupported (owner). |
| I6a | src/pages/index.astro:160 | Also running privately: babyloop (…) and Uptime (…). | Also built privately: babyloop (…) and Uptime (…). | Q6: owner, 2026-11-30 (running state not claimed) |
| I6 | jev, connectiq-watchface-kit | — | unchanged | jev: infra.md@5e810f3 (CPU only). watchface: mcp/server.py 5 tools, bench/tasks 10, skill (58ef5d7, 5de0deb); Store = README link only (dcc2632). Uptime "running": not verified live (Q6) |
| I7 | OSS block, index.astro:5 import + :140 "snapshot 2026-11-02" | Source: GitHub, author vryzhenko, snapshot 2026-11-02. | unchanged — refresh deferred to v2.2 (Q9) | counts re-checked 2026-11-30 via `gh pr list --author vryzhenko`: clio 13/1, clio-knowledge 6/1, toolkit 4/0 = 23 merged, 2 open (unchanged) |

## 3. `/work/*`

| # | where | v2 (live) | v2.1 (final English text) | evidence |
|---|---|---|---|---|
| W1 | src/pages/work/index.astro:51 | The platform as an interactive graph, with animated flows: How I work → | How the platform works day to day: How I work → | graph removed in v2 (e8d72fb, cdad857) |
| W2 | src/pages/work/platform.mdx:147 summary | How Uptime, the tablet and the Stream Deck work | How Uptime and the tablet work | H12 |
| W3 | src/pages/work/platform.mdx:158 | - A **Stream Deck** on the laptop has one key per project: it reattaches to that project's agent session. | *(bullet removed)* | H12; also wrong in v2: deck/README.md@478539f:3 "one key per running session" |
| W4 | src/pages/work/platform.mdx:155-156 | An old **tablet** (iOS 12, ES5-only JavaScript) shows it; one button launches an agent for a project with a prompt taken from Notion — never from text typed on the tablet. | (Q7: button removed) An old **tablet** (iOS 12, ES5-only JavaScript) shows it; a waiting agent can get a one-line reply from it, under strict rules (see the Uptime case). | contradicts work/uptime.mdx:55 ("An earlier button that started a new agent from the tablet was removed"); uptime-board README@a845cc2 (reply rules) |
| W5 | src/pages/work/platform.mdx:39 | …newer changes go through pull requests that only I merge. | unchanged | auto-merge clause dropped (see H7); permissions.md@478539f:41-42 |
| W6 | src/pages/work/uptime.mdx:66 | separate morning, day, evening and night screens | separate main, morning, evening and night screens | uptime-board README@a845cc2:8-9 (screens: main, project, agent, morning, evening, night) |
| W7 | src/pages/work/jev.mdx:201 | …and one corporate-ticket pattern is a documented miss… | …and three internal/corporate-content patterns are documented misses… | jev docs/preregistration-l10 @8bdc86a:190 (three misses). Exact sentence tail kept |
| W8 | src/data/stack.json:166 (platform Infra) | "Stream Deck+" | *(item removed)* | H12 |
| W9 | snapshot numbers in jev/platform/uptime (tests 1,304; 40 wiki commits; 93 commits/57 PRs; 4 procedures; 6 checks) | — | unchanged (dated: "snapshot 2026-11-03/04/05") | true as of the snapshot (data/snapshots/*.json); today 1,312 tests, 150 wiki commits, 128 commits / 79 PRs, 17 procedure files. Refresh = Proposed addition P4 |

Everything else on the checked pages: **true** with evidence in the A2 tables (scratchpad copies summarised in the log):
jev case 33 of 43 claims true (CPU i5-9500T, loopback API, 1 Ollama slot, L11-L13g results, 15 ADRs, 313 eval cases, 10 preregistrations);
platform case: 10 policies S1-S10, verifier GO/STOP + PASS/FAIL, read-only verifier, freshness gate, 3 incidents → rules, Trivy 0.56.2, gitleaks;
uptime case: hooks (11 events), reply rules, ES5 + 10 s polling, Notion snapshot every 5 min, bearer token; watchface 6/6.

## Not found / need Vitalii (answers 2026-11-30)
- Q1 Backup → keep, owner-verified: "nightly restic, integrity-checked; restore tested" (H16).
- Q2 Phone via SSH → removed.
- Q3 git-guard → installed on the home server, text unchanged. Build machine: gitleaks 8.30.1 installed (hash = home server), hooksPath pending terms.txt (DoD release condition).
- Q4 prompt-kit skill phrase → removed (I2 already without it).
- Q5 job-radar → (a), no "job text deleted".
- Q6 → "Also running privately" becomes "Also built privately" (I6a).
- Q7 tablet launch button → removed (W4).
- Q8 Connect IQ Store → ok; link checked again in B2.
- H11 → owner wording: "A home server (WSL2) runs agents and services; the laptop is a thin client".
- Q9 snapshot refresh → deferred to v2.2; snapshot stays 2026-11-02 (snapshot.sh needs the jev venv + run log, home server only).
- I5 → owner text (see row I5). bm25 agent recall@5 reconciliation: README:95 0.214 = iter2.json (3/14, recomputed from per_question ranks); qrels-baseline.json 0.143 = `recall@5_files` (2/14, qrels.py:253) from a separate qrels run; one question differs, cause not determinable read-only. No bm25 number on the site.
- Q10 I5 form → default: tag `Paused`, text = owner sentence after "agent-memory (paused): ".
- Not touched by instruction: certifications, "Learning next".

## Proposed additions (need decision; NOT in v2.1)
- **P1 flow engine**: role-based engine (worker / reviewer / product) with a no-LLM tick that drives PRs; phase 6 merged (#7, CI green, 14 parity tests / 412 checks per STATE.md), **no live run of the new engine yet**. Too early for the site.
- **P2 second machine (build node)**: conventions/machines.md@478539f (build node entry); 28 threads, RTX 3060, own Ollama; roadmap §12: CI projects run there. Would change H11 to "two home machines". Name must stay private.
- **P3 uptime-board /flow screen**: not found (only a dead `flow()` renderer, web/board.js:443-452). Not a candidate.
- **v2.2 list**: snapshot refresh (Q9/P4); orphan OG image `public/og/work-interview-bootcamp.png` (page removed in v2; og-fresh WARN).
- **P4 refresh snapshots**: run `scripts/snapshot.sh` on the home server (needs jev run log) → new numbers in case studies. Needs the server reachable.
- Side findings (not site): `~/apps/_inventory/facts.md` is missing though ~/apps/CLAUDE.md cites it; flow origin/main STATE.md:132 still says phase 6 `doing`; job-radar card had no link while README of portfolio may describe it (check in B2 grep).

## Review (A4, opus, clean context) — verdict GO
16 citations checked via `git show <sha>:<path>`, all found; no private data. Should-fix items applied: H6 (Rules live in global
agent instructions), H8 ("by rule"); H7/W5 auto-merge clause later dropped (no provable auto-merged PR), H1 (sensitive = classified by the router), H10 (LAN exception), I2 (bash/zsh per OS),
I5 (n=33), paths/lines, release-level wording. Kept on purpose: "a second agent checks every plan and result" (platform.mdx:5,6,10,
work/index.astro:29) — the sentence is scoped to infrastructure changes, which are L2 and always get the verifier (process-tiers.md@2203e03).
Answers and open items: see "Not found / need Vitalii".
