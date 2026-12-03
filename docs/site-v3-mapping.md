# site-v3 mapping: canon section → file edit

Status: STOP 1 approved 2026-12-03: D1, D3-D9 as proposed; D2 changed (both home groups stay).
Nothing is added for open `[?]` items; the AI line ends at "OpenAI API". Line numbers: HEAD cecc0d0.

## §1 Facts
| canon | edit |
|---|---|
| 9+ years | cv-variants.json:6,13 and cv.json:4 "8+" → "9+"; stack.json:22 item removed with §2; index.astro already says 9+. root-site/llms.txt:3 → D9 |
| Most recent job | cv.json:9 already "09.2023 – 10.2026", no change; past tense via §5, §6 |
| Site title | profile.json:4 → "Full-Stack Engineer · Applied AI". index.astro:79 meta description → D9 |
| CV headlines | §3; /cv headline cv.json:3 → D3 |
| Availability | index.astro hero only: "Available now" under the h1, existing `.facts` style. Not in PDFs |
| Certifications | index.astro:180-184 and build-cv.py:113-117 render from profile.json: "DeepLearning.AI: Agentic AI; Spec-Driven Development with Coding Agents · Anthropic Academy: 8 courses" (count computed). "8 courses" links to /cv#certifications (id added at cv.astro:75). /cv keeps the full list |
| Portfolio link in PDFs | already in place, no change |
| PDF file names | existing two unchanged |

## §2 Skills → stack.json `professional.groups` (renders /stack, /cv, PDFs)
Replace the 6 groups with these. Items are split so that joining with ", " reproduces the canon text.
- **AI & LLM**: "MCP tools (design, contracts, E2E tests)" · "structured outputs (JSON Schema)" · "agent evals" · "context engineering" · "Claude Code (skills, hooks, sub-agents)" · "OpenAI API"
- **Frontend**: "TypeScript" · "Angular (signals, standalone)" · "RxJS" · "NgRx" · "Module Federation" · "Web Components; also React"
- **Backend**: "C#/.NET" · "REST APIs" · "MS SQL; Node.js and Python/FastAPI in own projects"
- **Delivery**: "Jenkins" · "GitHub Actions" · "Docker" · "Nx monorepo" · "release-line backporting"
- **Testing**: "Playwright (E2E, agent eval runs)" · "Jest" · "NUnit"
- **Diagnostics**: "performance profiling (CPU/GPU, heap snapshots)" · "Grafana" · "SQL" · "dependency and image scanning (Black Duck)"
- Practices group removed. The `[?]` on the AI line: nothing is added to it.
- How-I-work line → D4.

## §3 CV variants
- cv-variants.json `applied-ai`: headline "Applied AI / Forward Deployed Engineer | Full-Stack TypeScript · .NET | LLM Features, MCP, Agent Evals"; summary 8+ → 9+ (+ D4).
- `full-stack`: headline "Senior Full-Stack Engineer | Angular · TypeScript · .NET | Front-End Architecture & Performance"; summary 8+ → 9+ only.
- `frontend` (new): file public/cv/vitalii-ryzhenko-cv-frontend.pdf; headline "Senior Frontend Engineer | Angular · TypeScript | Front-End Architecture, Performance & Testing"; summary:
  > Senior frontend engineer with 9+ years building enterprise, healthcare and e-commerce web platforms with TypeScript and Angular, also React. I own complex features end to end, design shared libraries and lazy-loaded architecture, find and fix rendering, bundle and runtime-performance bottlenecks, and keep quality high with unit and end-to-end tests. I also ship LLM features to production and use AI coding agents daily.
- Experience group order (Creatio): applied-ai AI → L4 → Performance → Platform → Quality; full-stack Performance → Platform → Quality → L4 → AI; frontend Performance → Platform → Quality → AI → L4. "Platform" = "Platform & product".
- Skills group order: applied-ai AI, Frontend, Backend, Delivery, Testing, Diagnostics; full-stack Frontend, Backend, AI, Delivery, Testing, Diagnostics; frontend (as in the owner's Frontend PDF) Frontend, Diagnostics, Testing, Delivery, Backend, AI.
- profile.json `cv[]`: add `{"id":"frontend","label":"Frontend","file":"cv/vitalii-ryzhenko-cv-frontend.pdf"}` last → third button on /cv and home.
- build-cv.py: build 3 variants; print pages per variant; exit 1 if any is not 2 (reportlab `doc.page`, no new dependency).

## §4 Experience (cv.json). New bullets go to the end of their group (home uses bullets by index)
**AI & agent tooling**
- add "Compared models on the same prompts for token cost and output quality, with tests and evals scored on screenshots and output."
- bullet 2: "…under the client's truncation limit; wrote a spec per task (SDD) and improved the team's agent skills and commands."

**Customer escalations (L4)**
- bullet 1: "…traced to root cause using logs, CPU/GPU profiling (Windows Performance Analyzer), Grafana, database and web-farm diagnostics, pod logs on AKS clusters across regions and Azure portal metrics, delivered a fix, …"
- add "Debugged in customer environments, adapted the product to customer requirements within incidents and delivered changes through the cloud team in maintenance windows."
- add "Traced slow loading for customers in Australia to the location of the CDN serving the platform's static resources; identified memory leaks in backend services owned by other teams."
- remove "Coordinated delivery across several teams: …"

**Front-end performance & architecture**
- add "Migrated Angular and Angular Material across multiple major versions; rewrote components to standalone, signals and the new control flow; coordinated the rollout across product domains: ran other teams' test products and packages, triaged and handed off the defects." (`[?]` version range: not added)
- add (text from the owner's Frontend PDF) "Found and fixed memory leaks from RxJS subscriptions that were never unsubscribed and request races: compared heap snapshots in Chrome DevTools, traced which objects kept references alive, and added proper teardown."
  — the plain append would read "…added proper teardown and request races", so the words are placed after "unsubscribed" → D8

**Product features → "Platform & product"**
- last bullet: "…remediated dependency and container-image vulnerabilities found by Black Duck."
- add "Built and maintained the 7.x → 8.x dashboard schema migrator; maintained modules for external developers."

**Quality**
- append "; migrated Protractor tests to Playwright; maintained Jenkins pipelines (build, test, scan and deploy steps) and SQL deployment scripts (Python); researched WCAG and introduced linters and standards company-wide."

**DataArt**: add `context` "US clients · cross-functional distributed teams · regular client calls"; replace the 3 bullets with:
1. "US benefits-tech startup (~1 yr): built the web app from scratch with React, Redux and Redux-Saga: benefits screens, enrollment pages and admin settings management, with tests." (`[?]` "enrollment pages": used as written)
2. "E-commerce platform (2 yrs): reworked the UI with Angular and NgRx, implemented WCAG accessibility, improved page performance and expanded test coverage (Cypress E2E); CI/CD on Jenkins."
3. "US telehealth provider: built a proof of concept on AWS (IoT Core, Lambda, S3) and extended an existing webOS device app connecting patients and doctors with real-time health metrics."

**Cut list** (only while a PDF is over 2 pages, in this order; changes cv.json, so /cv too). Proposed wording → D8
1. "Owned technical research and implementation of WhatsApp Business template management via Twilio (~50 unit tests)."
2. "Built an agent-skill orchestrator (~15 contract tests) and a personal agentic workflow."
3. delete "Moved a heavy code editor…"
4. "Built routing and a library for the web-client mode running the AI assistant in an Outlook add-in."
5. Ciklum: "Automotive fleet CRM: Angular, NgRx and Nx on a .NET backend; performance and test automation (Cypress, Jest)."

## §5 Home (index.astro)
| item | edit |
|---|---|
| Hero | h1 from profile.title; "9+" stays in the facts line; add "Available now" |
| Intro | replace the whole `.lead` (:83-88) with the canon paragraph, verbatim |
| Most recent role | h2 :103 → "Most recent role"; sub line → company · role · period; keep both groups, 3 engineering + 3 AI bullets (D2). Engineering bullets are picked by their text, not by position, so additions and cuts do not shift them |
| Open source, In front of customers | keep (L4 list on home grows to 5 bullets and follows cv.json) |
| Selected work | array: keep jev, Agent platform, prompt-kit, job-radar; delete agent-memory and the "Also built privately" line (:176-178) |
| git-guard, connectiq-watchface-kit | to /work → D7 |
| Certifications | short form (§1) |
| Learning next | delete :186-189, profile.json `learning` (no other reader) and the mention in its `$comment` |

## §6 Stack
- stack.astro:17 "At work" → "Professional experience"; content comes from §2.
- "shipped an analytics agent to production (most recent role)" → D5.
- Projects: case pages (jev, platform, uptime, babyloop .mdx) read the same stack.json entries, so the
  entries stay; add a `line` field that only /stack renders; entries without `line` (uptime,
  interview-bootcamp, portfolio) are not shown on /stack → D6.
- stack.astro:12-15 and meta description :9 promise versions → D6.

## §7 /how-i-work/
Not in this release. No edit.

## Conflicts with existing checks
- scripts/forbidden.sh:47-48 fails the built site on "9+ years" (canon requires it) and on "Forward Deployed" → D1.
  The same rule has failed the main deploy since #38, so the live site is still v2.1.0.
- scripts/forbidden.sh does not read PDFs; absent/present strings in PDFs are checked by text extraction.
- Site-only strings ("Available now", "Most recent role", "Professional experience") are not expected in PDFs.

## Decisions (STOP 1)
| id | question | proposal |
|---|---|---|
| D1 | forbidden.sh rules | replace `9\+ years` with `8\+ years`; keep the "Forward Deployed" rule (holds with D3) |
| D2 | home has two groups (3 engineering + 3 AI bullets); canon says "keep 3 bullets" | **owner's choice: both groups under "Most recent role"** |
| D3 | /cv headline | "Full-Stack Engineer · Applied AI \| Full-Stack TypeScript · .NET \| LLM Features, MCP, Agent Evals" |
| D4 | How-I-work line: it is a fragment, and "site" has no named place | sentence "I work with spec-driven development (SDD) with coding agents on my own agent harness (skills, hooks, independent verifier)." at the end of the applied-ai summary and the /cv summary |
| D5 | §6 replacement phrase vs §2 AI line, which has no analytics-agent item | drop the item (§2 wins), phrase not added |
| D6 | one line per project: which 4–6 technologies; the "versions" sentence | jev: Python (FastAPI), Ollama, Claude via `claude -p`, Next.js, preregistered evals · Agent platform: Claude Code (skills, subagents, hooks), Bash checks, gitleaks, Docker Compose, Tailscale · babyloop: the canon sentence · watchface: Garmin Connect IQ (Monkey C), Python, MCP server, Claude Code skill. Delete the versions sentence; description "Technologies I use at work and in my own projects." |
| D7 | /work lists case studies only | short "Other projects" list under the cases: the two names with their current home texts |
| D8 | cut-list wording; memory-leak word order | as written in §4 above |
| D9 | strings next to the canon: "Senior…" in home meta description; "8+" in root-site/llms.txt | drop "Senior"; 9+ in llms.txt (published separately by the owner) |

## Round 2: owner's changes after review of 2627e73 (they override the rows above)
- build-cv.py: a group heading is kept together with its first bullet.
- cv.json headline; memory-leak bullet word order; first L4 bullet puts the methods in brackets.
- "TypeScript, Angular, .NET" in the home meta, the facts line and the Applied AI summary; Full-Stack summary ends the list with "(also React)"; SDD sentence starts "I practice".
- "at work" wording removed: stack meta, og.json stack title (image rebuilt), llms.txt. llms.txt also: no "Python" in the brackets, three PDFs, case titles and How I work line as on the site.
- Quality is two bullets. Skills: "Web Components" / "React (also)" and "MS SQL" / "Node.js, Python/FastAPI (own projects)" are separate items.
- Further owner changes: platform case name on home matches /work; "median close ~1 week"; Backend: "Node.js (supporting services)" and "Python/FastAPI (own projects)".
- Latest: Frontend skills end "also React"; home platform card starts "Risk-tiered pipeline:"; /stack uses the full platform case name and "What I have worked with professionally"; llms.txt "(TypeScript, Angular, .NET)"; build-cv.py fails when a group heading ends a page.
