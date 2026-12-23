# CURRENT_STATE — site-v4.3 (ready to send to an architect, engine arch v47)

Task (owner, 2026-12-23): check that every page is up to date; add "why not just Claude". The landing-fix phrase is in PR #50.

## Done in this PR
- How I work: new blocks "My role" and "Why not just Claude?" in section 1; diff guard removed (engine v46); screenshot timeouts (v47); 47 architecture versions.
- jev: GPU experiment L14b (December), console on demand, 12 preregistrations, Arena still without a result.
- root-site: title aligned with the site; llms.txt line.
- Checked, no change: Home, CV page; open-source counts (23 merged, 2 open) match GitHub on 2026-12-23.

## Left
- Owner: merge, then publish root-site (`scripts/publish-root-site.sh`): the live llms.txt still links to removed pages.
- After a real power-off of machine A: drop the "not powered off" note. Screen grading verdict on Dec 29; same-task comparison with plain Claude.

---

# CURRENT_STATE — site-v4.2 (How I work: results and cost, engine arch v45)

Task (owner, 2026-12-23): show the engine changes, metrics and results as of 2026-12-23 (comparison by GitHub, 09:30 UTC, from the owner's research chat). Draft PR: owner picks what stays.

## Done in this PR
- Recheck at 10:25 UTC against GitHub and argo main (after PR #222): hero is median engineer PR → main 19 h → 1.4 h, 11 of 21 merged by the lead agent (was 2 of 39), 42 architecture versions.
- Recheck fixes: only one screen has been graded so far (not "1 of 10 passed"); red main 1 of 100 without the old baseline (all 9 red runs fell within about two hours on Dec 10); scheduled promote 0 of 8 → 5 of 6; queue limit is per project; engineer tools described as "none for the web or GitHub".
- Not recounted (from the research chat): cost per PR, 174 of 334, 21 of 94, reviewer 10 vs 8 of 12.
- Lead agent merges code, screens and thread PRs after green CI + reviewer approval (v34–v36, v42); fast path; triage every 10 min (v31, v40); screen grading from frames (v37, v41); engineer under its own OS account on one machine (v35); second-opinion model removed (v33).
- Evidence and a new "What it costs" block, with the honest minuses; no claim of beating plain Claude.
- History v6, risks, FAQ, rights matrix, gates, patterns, diagram labels.

- Failover (v44, from the owner's argo balancer page): "When a machine goes off" in section 2, six timelines with a switch (all six listed without JS) and a who-does-what table; steps, logs, FAQ, history and a new risk updated. Takeover of landing: tried on live machines on Dec 23 (lead agent on A stopped for 20 min, no power-off).
- My boundary per v45: merge rules, database schema, data, access rights, new packages, CI. Architecture versions: 45.

## Left
- After the engine fix for a cancelled CI run (merged Dec 23) works on the live machines: drop that bug from the "Landing takeover" risk. After a real power-off of machine A: drop the "not powered off" note.
- Owner: choose what to show, merge, publish root-site for llms.txt.
- Screen grading verdict on Dec 29; same-task comparison with plain Claude.

---

# CURRENT_STATE — site-v4.1 (How I work brought to engine arch v30)

Task (owner, 2026-12-21): bring How I work in line with the changes to the machines and the engine logic since v4 (engine arch v20 → v30).

## Done in this PR
- Hero recounted from GitHub on 2026-12-21: 104 merged PRs in 8 days, 30 architecture versions, 12 changes landed by the engine itself (9 under the engineer App).
- On-duty shifts on any machine (v27, v28): Queue step, constraints, system diagram, FAQ; new version v5 in "How it grew".
- Rulesets on both repositories (v21, v25) and the lead agent bypass of required checks: D2, risks.
- Captain answer = Approve in a GitHub review, PR assigned to me (v26, #115): steps, scenario, D3, patterns, diagram label.
- Proof gap goes to the reviewer (v24), fix round and diff guard (v22): steps and gates table; guardrails pattern.
- Morning summary at 07:00, phone view (inbox v3), weekly retro check (v29, v30): logs.
- New open risk: red main longer than an hour.

## Left
- Owner: review, merge, live check; publish root-site for llms.txt.
- Not run here: a11y Playwright tests (no browser in the cloud session). Build and forbidden.sh green.
- Numbers still to recount: tokens per merged PR (Dec 17), my median wait (baseline 82.5 min, Nov).

---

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
- Merged 2026-12-18 (#45), deploy run green; CHANGELOG entry added. Owner: tag v4.0.0 on 36a76d0, publish root-site (scripts/publish-root-site.sh) for llms.txt, live check in a browser.
- Numbers to recount at release: tokens per merged PR, my median wait time (baseline 82.5 min, Nov).
