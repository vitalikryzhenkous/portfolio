# CURRENT_STATE — site-v2.1

Task: fact-fix release v2 → v2.1 (text/data only). Branch: site-v2.1 (from main 4c72bfc).
Spec (after A3): docs/site-v2-to-v2.1.md. Log: docs/log/2026-11-30-site-v2.1.md.
Previous release notes (site-v2): git show 4c72bfc:CURRENT_STATE.md.

## Sibling repos at audit start (fetched 2026-11-30, all clean, 0 behind → pull was a no-op)
jev 3529f0f · prompt-kit ba35a08 · git-guard b25bb7d · job-radar 06e1e0e · agent-memory 95c6803 ·
flow 0a3a77a on branch phase-6b (origin/main 13d662b; facts taken from origin/main, phase-6b noted) ·
agent-wiki 0493a14 · uptime-board c3198b6 · connectiq-watchface-kit dcc2632

## Definition of Done
- [x] docs/INVENTORY.md refreshed (A1 haiku, 13:3x)
- [x] every site claim has status + evidence: docs/site-v2-to-v2.1.md (changes) + docs/audit/2026-11-30.md (full tables)
- [x] reviewer verdict GO recorded (A4 opus, spec "Review" section)
- [x] STOP 1 approved by Vitalii (2026-11-30)
- [x] build green, greps green, links 200, git-guard green (local; CI pending on PR #41)
- [x] hooks enabled on the build machine with a non-empty terms.txt before merge (H13/I3 unchanged → must be true at release)
- [ ] PR open on site-v2.1; STOP 2 "ship" received
- [ ] live verified after deploy; tag v2.1.0 pushed; CHANGELOG updated
- [ ] CURRENT_STATE.md: what was done, what is left, open questions

## Decisions
- Phase A docs are committed on site-v2.1 too (no commits on main).

## Progress (2026-11-30)
- Phase A done: inventory, drift audit (docs/audit/2026-11-30.md), spec (docs/site-v2-to-v2.1.md), review GO, STOP 1 approved.
- git-guard on the build machine: gitleaks 8.30.1 (hash = home server), terms.txt 54 (owner), global hooksPath on; pytest 26/27 (test isolation bug in git-guard, accepted).
- B1 applied; B2 local: build 0, strings 27/30 0 failures, links 0 broken + 37/37 external 200, forbidden PASS, og-fresh PASS.
- Left: PR review (STOP 2 "ship"), merge by owner, live verify, tag v2.1.0, CHANGELOG.
- v2.2: snapshot refresh; orphan public/og/work-interview-bootcamp.png.
