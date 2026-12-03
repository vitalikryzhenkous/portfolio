# CURRENT_STATE — site-v3

Task: align the site and the CV PDFs to one canon (text/data only; the only visual additions are the
"Available now" label and a third CV download link). Branch: site-v3 (from main cecc0d0). **Released: v3.0.0.**
Spec: kept locally, not in the repo. Mapping: docs/site-v3-mapping.md. Log: docs/log/2026-12-03-site-v3.md.
Previous release notes (site-v2.1): git show cecc0d0:CURRENT_STATE.md.

## Plan
1. Inventory (subagent, haiku): refresh docs/INVENTORY.md; list where years, the Creatio period,
   certifications and skills are rendered; who reads profile.json `learning`. → check: file:line entries spot-checked.
2. Mapping review (main, sonnet): docs/site-v3-mapping.md. → check: STOP 1, owner approval.
3. Content (subagent, sonnet): data + index/stack/cv pages; third CV variant; build-cv.py fails unless each
   PDF is 2 pages. → check: 3 PDFs, page counts printed, cuts logged.
4. Critical review (clean-context subagent, opus, read-only): dist text + PDF text vs spec. → check: GO/STOP.
5. Verify (main, sonnet): build, strings, links, forbidden.sh, og-fresh, a11y, git-guard hooks. → check: all green.
6. Deliver: one PR, not merged; STOP 2 ("ship"); after deploy live checks, tag v3.0.0, CHANGELOG.md.

## Definition of Done
- [x] docs/INVENTORY.md refreshed; docs/site-v3-mapping.md exists; STOP 1 approved
- [x] spec §1–§6 applied, nothing extra; every [?] either answered by the owner or left unchanged and listed
- [x] 3 PDFs built from the same data, each exactly 2 pages; cuts logged
- [x] absent/present string lists green on site and PDFs
- [x] reviewer verdict GO recorded
- [x] build, links, forbidden.sh, git-guard green (local + CI)
- [x] PR open on site-v3, not merged; STOP 2 pending
- [x] CURRENT_STATE.md: done, left, open questions

## Progress
- 2026-12-03: branch created, plan written.
- 2026-12-03: steps 1-2 done; waiting for STOP 1 (decisions D1-D9 in docs/site-v3-mapping.md).
- 2026-12-03: step 3 done (content applied; 3 PDFs, 2 pages each, no cuts; build and forbidden.sh pass). Next: step 4 review.
- 2026-12-03: steps 4-5 done: reviewer GO; local checks green (a11y 21/21). PDFs: 2 pages each, no cuts.
- 2026-12-03: STOP 2 not given; owner's 11 fixes applied, checks green.
- 2026-12-03: "ship"; PR #43 merged (c859bff), deploy 47141975417, live checks green, tag v3.0.0, CHANGELOG.md.

## Left
- Owner: publish root-site (bash scripts/publish-root-site.sh --push) for the llms.txt change.

## Open questions
- Unanswered [?], nothing added: AI skills line beyond "OpenAI API"; Angular version range; extra metrics.
- README.md:23 still describes two PDFs.
- Missing spaces around separators in the contact rows and before "GoatCounter" in the footer.
