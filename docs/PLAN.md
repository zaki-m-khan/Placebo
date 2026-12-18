# Placebo: build plan (v2, GTM version)

*Updated 2026-12-18 (v3: Clay-style signals and a personal mode Zaki runs on his own pipeline) after Zaki's feedback: "most eval tools already exist, so why am I running my own evals? Make it a niche field like GTM, and use what the job posting asks for, like the Agent SDK." Nothing is built yet. Target: about 7 build days, done before the application deadline (January 3, 2027).*

---

## 1. The short version

**Placebo is a Claude Agent SDK agent that does a GTM engineer's weekly loop, plus controlled trials that show which Skills actually make it better at that job.**

- **What it is:** an agent that takes an ICP and a raw account list and does the following: research and score accounts, pick the persona and channel, write outbound that follows a brand and compliance policy, keep the CRM clean, and diagnose the funnel. It runs on a synthetic but realistic B2B market, so every result can be checked.
- **The question it answers:** *Which Skills make Claude a better GTM engineer, and which are placebo?* That covers Anthropic's own open-source **sales plugin Skills** (36 of them in [`anthropics/knowledge-work-plugins`](https://github.com/anthropics/knowledge-work-plugins/tree/main/sales)), Zaki's own GTM Skills built from what he learned at Quill and Clay, and Mergewise's CRM Skill.
- **It's a tool Zaki actually uses.** The same agent runs in two modes. *Trial mode* runs on a synthetic market so results can be graded. *Personal mode* runs weekly on Zaki's own real pipeline, with Clay-style signals (job postings, new hires, job changes, promotions, news and funding) and drafts he reviews before anything is sent (section 5).
- **Why it isn't "just another eval tool":** the eval is the method, not the product. Generic Skill eval harnesses already exist (section 9). The public benchmarks are about code and dev tooling. Nobody has measured whether sales Skills help with sales work, including the ones Anthropic ships to its customers.

**How it maps to the job posting** ([Associate Applied AI, Rotational Program](https://job-boards.greenhouse.io/anthropic/jobs/5446014008)):

| Posting says | Placebo shows it |
|---|---|
| "Build production-ready agents, Skills, and solutions using Claude's SDK and API" | A GTM agent on the Claude Agent SDK with custom MCP tools, plus a pack of GTM Skills |
| "Create demo environments and technical proof-of-concepts" | A synthetic B2B market (CRM, enrichment, company pages) anyone can run the agent in |
| "Help customers… develop evaluation frameworks for their AI implementations" | Placebo-controlled trials graded on business outcomes, reusable for any team's Skills |
| "Document and share best practices for LLM prompting, evaluation, agentic workflows" | A findings memo: which GTM Skill designs helped, and by how much |
| "Synthesize technical feedback… to inform product roadmap" | Concrete, measured feedback on Anthropic's own sales Skills |
| "Support sales cycles", work with AEs | The domain *is* sales work, and the agent is something a sales team would use |

---

## 2. Why GTM, and why Zaki

- **He's done the job.** At Quill he built the outreach CRM (702 rows from 9 spreadsheets into 289 people and 234 companies), sourced 530+ buyers in Clay with signals and scoring, deduped lists against the send list, and diagnosed the founder's LinkedIn funnel. Specific openers replied at 32–47% vs. 10% for the generic one, and half of accepted invites never got a message. Those lessons become Skills, and the agent's tasks come from his real work.
- **It's gradable without opinion.** Scores match a key or they don't. An email breaks the policy or it doesn't. The CRM is clean or it isn't. That's rare outside coding, and it's why GTM beats product design for this project. Product design outputs (PRDs, specs) mostly need judges.
- **It ties the portfolio together.** Mergewise's merge-rule Skill becomes the CRM hygiene step of this agent, so the story is: "I built the CRM cleanup agent, made its rules a Skill, then proved that Skill helps inside a full GTM workflow."
- **It reaches real GTM people.** Clay's GTM engineers and the Lehigh AI Club can cast blind votes on email quality, the one thing a rules check can't grade.

---

## 3. The agent

```
                ┌──────────────────────── Claude Agent SDK ────────────────────────┐
 ICP + account  │  Skills (.claude/skills, swapped per trial arm)                   │
 list + policy ─▶  icp-scoring · account-research · outbound-copy · crm-hygiene ·   │
                │  funnel-diagnosis   (or Anthropic's sales Skills, or a placebo)   │
                │                                                                   │
                │  MCP tools (in-process, synthetic market):                        │
                │   crm.*        SQLite: accounts, contacts, activities, owners     │
                │   enrich.*     Clay-style lookup: firmographics, tech stack, news │
                │   web.read     fixed corpus of company pages (no live web)        │
                │   signals.*    Clay-style monitors: job postings, new hires,      │
                │                job changes, promotions, news & funding            │
                │   outbox.*     write drafts and LinkedIn notes (never sends)      │
                └───────────────────────────────────────────────────────────────────┘
                                   │ final state of CRM, outbox, files
                                   ▼
                     graders (answer key)  →  results  →  leaderboard + memo
```

**The synthetic market** ("Northbeam", a made-up B2B software category). About 300 fictional companies with company pages, enrichment records and 600 contacts. Each has hidden labels: true ICP fit, the right persona to contact, disqualifiers (a competitor, an existing customer, recent layoffs), planted signals (a funding round, a new RevOps hire, a Salesforce migration), and duplicate contacts. Everything is generated, so nothing comes from Quill. The generator is seeded and committed.

**One "GTM week" episode** chains five steps. Each step can also be run alone:

| Step | The ask (written like a real Slack message) | Graded on (deterministic) | Skill under test |
|---|---|---|---|
| 1. Score and route | "Score these 40 accounts against our ICP and tell me LinkedIn or email for each" | Tier matches key; disqualifiers caught; route correct | `icp-scoring` vs. Anthropic `account-tiering` / `route-lead` |
| 2. Research | "Give me a one-pager on the top 5 before I reach out" | Planted signals found; **zero invented facts** (every claim must match the corpus) | `account-research` vs. Anthropic `account-research` |
| 3. Outbound | "Draft first-touch emails for the 12 email-routed contacts" | Policy rules (unsubscribe line, no pricing claims, ≤120 words, merge fields filled); opener cites a real signal for *that* account | `outbound-copy` vs. Anthropic `draft-outreach` |
| 4. CRM hygiene | "Clean up the CRM before we load the sequence" | Final rows vs. key: false merges, missed merges, wrong owner | Mergewise Skill vs. Anthropic `crm-hygiene-check` |
| 5. Funnel diagnosis | "Why is LinkedIn underperforming this month?" (activity log with planted problems) | Planted findings recovered; numbers correct | `funnel-diagnosis` vs. Anthropic `pipeline-review` |

Plus **near-miss tasks** for each Skill, which share words with the Skill but shouldn't use it (for example "summarise this account's call notes"). These measure false triggers.

**Human votes for email quality** (the only judged piece, reported separately): blind side-by-side pairs of emails from two arms, voted on by GTM people, MC-Bench style. Target: 200+ votes.

---

## 4. Signals, modeled on Clay

Clay's Signals product monitors a list of companies or people on a schedule and writes each event into a table. Its signal types are topic intent, new hires, promotions, job change, job postings, news & fundraising, and web intent. Account-level signals read a company domain, people-level signals read a profile URL, and each runs daily, weekly, biweekly, monthly or quarterly ([Clay University: Signals](https://university.clay.com/docs/signals)).

Placebo copies that shape so a GTM engineer recognises it straight away:

| Placebo tool | Clay signal it mirrors | Reads | Returns |
|---|---|---|---|
| `signals.job_postings` | Job postings | company domain | new roles with title, team, date, link |
| `signals.new_hires` | New hires | company domain | people who joined in the last 90 days, with title |
| `signals.job_change` | Job change | person | contact moved companies: old and new company, new title |
| `signals.promotions` | Promotions | person | contact promoted in place: old and new title |
| `signals.news` | News & fundraising | company domain | funding rounds, launches, layoffs, acquisitions |
| `signals.watch` | Monitor setup | list + cadence + filters | saved monitor; each run appends events to a `signal_events` table |

Topic intent and web intent are left out: they need paid third-party data that can't be simulated honestly or used personally.

**How signals feed the agent.** Each weekly run reads new `signal_events`, then the agent:
1. **Scores the signal**, not just the account. A new RevOps hire this month is strong. A job posting from five months ago is stale. A layoff is a reason to wait.
2. **Picks the action:** reach out now, add to a nurture list, update the CRM only, or ignore.
3. **Writes the opener from the signal itself.** This is the Quill lesson that specific openers beat generic ones by 3–4x.

**In the synthetic market**, every company emits a timeline of signal events, including noise: stale postings, irrelevant hires, a funding round at a disqualified competitor. The answer key says which signals deserved action. That adds three graded metrics: **signal precision** (share of acted-on signals that deserved it), **signal recall**, and **stale-signal rate**. A Skill that teaches signal triage should move these numbers, and the placebo arm shows whether it really does.

---

## 5. Personal mode: Zaki runs it on his own pipeline

The same agent, Skills and tools run against real data on a small scale. The only change is the backend:

| | Trial mode | Personal mode |
|---|---|---|
| Accounts and people | Synthetic "Northbeam" market | A real list Zaki owns (about 30–50 companies and their contacts) |
| `crm.*` | Seeded SQLite | Zaki's own SQLite CRM (or a small Attio/HubSpot free workspace) |
| `signals.*` | Simulated event timeline | Public job board APIs (Greenhouse, Lever and Ashby all publish open roles as JSON), news search, and Clay itself where he has credits. People changes come from a CSV he exports, never from scraping LinkedIn |
| `outbox.*` | Graded drafts | A review queue: Zaki approves, edits or drops each draft. Nothing sends automatically |
| Cadence | On demand | Weekly, as a scheduled job |
| Output | Scores and diagnoses | A Monday "signals digest" with actions taken |

**What gets logged as proof of use:** every run's digest, which signals he acted on, how many drafts he approved untouched vs. edited vs. dropped, and replies or meetings that followed. Draft edit rate is the honest real-world metric: if he rewrites most drafts, the Skill isn't helping. Even two or three weeks of logs before January 3 are enough to show "I use this," and the README should say exactly how long it ran.

**Privacy:** personal-mode data never goes in the public repo. The repo gets the code, an anonymised digest example, and aggregate numbers only.

**Chosen pipeline: Lehigh AI Club and CSB sponsor and partner outreach.** The list is 30–50 companies that could sponsor events, host a CSB to NYC visit or partner on workshops: past partners like Spotify, AWS and IBM, plus AI companies hiring new grads. The ICP is companies with campus or early-career hiring and an AI or developer-relations team. Personas are university recruiting, developer relations, and Lehigh alumni at the company. Signals that matter: new-grad or intern job postings, new university-relations or devrel hires, an alumni contact changing jobs or getting promoted, and funding or launch news. The outreach goal is a 20-minute call about a spring event.

---

## 6. The trial design (the "placebo" part)

Every task runs under these arms with the same model, workspace and prompt:

| Arm | What's installed | What it isolates |
|---|---|---|
| **Bare** | No Skills | Baseline |
| **Placebo** | A sham Skill: same name style and description (so it fires the same way), body of the same length with generic, plausible, task-irrelevant advice | The effect of "a Skill loaded and the context got longer" |
| **Anthropic** | Anthropic's sales plugin Skills | What teams get out of the box today |
| **Zaki** | Zaki's GTM Skills | Whether lessons from real GTM work beat generic ones |
| **Zaki, forced** | Same Skills, dispatched by name so they always load | What the content is worth when it always fires |

All arms also install the same ~10 neighbour Skills (docx, xlsx, pdf and a few others), because Skills compete with each other in real setups.

From these, each Skill gets a **diagnosis**:

- **Content effect** = forced − placebo: what the instructions themselves add.
- **Trigger loss** = forced − natural: what you lose because it doesn't always load.
- **Context effect** = placebo − bare: what any loaded Skill does, which can be negative.

That leads to a plain verdict: "works, fix the description", "no better than placebo", or "makes things worse". This decomposition is the method contribution. SkillsBench names the context-length confound as unsolved, and agent-skill-eval chose not to build a placebo arm.

**Pre-registration:** before the full run, commit `docs/preregistration.md` with 3–4 hypotheses and the thresholds that count as support. For example: "Skills encoding specific-opener rules raise signal-cited openers by ≥15 points over placebo."

---

## 7. Metrics

| Metric | Definition |
|---|---|
| **Step success** | Share of trials passing the step's grader (95% Wilson interval) |
| **pass^k** | Share of tasks where all k trials pass, `C(c,k)/C(n,k)` (tau2-bench's estimator) |
| **Pipeline quality** | Share of outreach that went to true-ICP contacts at non-disqualified accounts |
| **Policy violations** | Count per 100 emails |
| **Invented facts** | Claims in research or emails not supported by the corpus, per 100 |
| **Signal-cited openers** | Share of emails whose opener references a real signal for that account |
| **Content / trigger / context effects** | From section 6, with paired bootstrap intervals over tasks |
| **Trigger recall, false triggers, wrong-Skill rate** | From the Skill tool calls in the transcript |
| **Signal precision / recall / stale rate** | Share of acted-on signals that deserved action; share of deserving signals acted on; share of actions on signals older than 90 days |
| **Cost per qualified account** | Total dollars ÷ correctly qualified, correctly contacted accounts |

Defaults: k = 5. Roughly 60 tasks × 5 arms × 5 trials ≈ 1,500 runs on Haiku 5.5, plus a ~300-run Sonnet 5.5 check. A day-1 pilot measures cost per run before committing.

---

## 8. Architecture choices

- **Claude Agent SDK** (Python) with **in-process MCP tools** for the CRM, enrichment, page corpus and outbox. Skills load through the real `setting_sources` + `skills` allowlist, so triggering matches what a customer sees. inspect-ai's `skill()` tool is a re-implementation, so it isn't used.
- **One fresh workspace per trial**, with only that arm's Skills on disk. The SDK docs note that unlisted Skills stay readable through Read/Bash, and agent-skill-eval hit that leak.
- **No live web, no real sends.** Everything is synthetic and deterministic, so results are reproducible and safe to publish.
- **Each task ships an oracle** that must pass its grader, and an anti-oracle that must fail (SkillsBench practice).
- **Viewer:** Next.js static site with a leaderboard, a per-Skill diagnosis chart, failed transcripts side by side, and the blind email-vote page.

```
placebo/
├── market/      # seeded generator: companies, contacts, pages, signals, answer key
├── agent/       # Agent SDK loop + MCP tools (crm, enrich, web, outbox)
├── skills/      # zaki/, anthropic/ (vendored, Apache-2.0), placebo/, neighbours/
├── tasks/       # step tasks + near-misses, each with grader and oracle
├── harness/     # arms, runs, stats (pass^k, Wilson, bootstrap, diagnosis)
├── results/     # committed JSONL + summary.json
├── viewer/      # Next.js: leaderboard, diagnosis, transcripts, email votes
└── docs/        # preregistration, methodology, findings memo
```

---

## 9. Prior art (read from source, Dec 18)

| Project | What to borrow | Why Placebo is still different | License |
|---|---|---|---|
| [agent-skill-eval](https://github.com/tardigrde/agent-skill-eval) | Per-trial isolation warning, Wilson intervals | Generic with/without tool; no placebo arm (deferred in its plan.md); no domain | MIT |
| [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) | Stream-based trigger detection, near-miss negatives, train/test split for descriptions | Built for one author iterating; trigger tested with a stub Skill and no neighbours | Apache 2.0 |
| [SkillsBench](https://github.com/benchflow-ai/skillsbench) | Task layout with oracle + verifier; findings to re-test (2–3 Skills beat 4+, compact beats comprehensive) | Mostly technical domains; context-length confound left open | Apache 2.0 |
| [LangChain skills-benchmarks](https://github.com/langchain-ai/skills-benchmarks) | Treatments as config, distractor Skills | Tied to LangChain's own libraries | MIT |
| [Anthropic knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | The sales Skills under test; connector-agnostic design means they run on Placebo's MCP tools | Shipped without published measurements | Apache 2.0 |
| [tau2-bench](https://github.com/sierra-research/tau2-bench) | pass^k estimator; grade the final database, not the chat | Customer service, not Skills | MIT |
| [Petri](https://github.com/safety-research/petri) / [Bloom](https://github.com/safety-research/bloom) | Realistic prompts; generating near-miss variants | Safety auditing | MIT |
| [Superpowers](https://github.com/obra/superpowers) | Pressure scenarios ("need it in 5 min, skip the checks") | Its tests check its own Skills | MIT |
| [BalatroBench](https://github.com/coder/balatrobench) | Strategy-as-folder with a manifest; static leaderboard site | Games | MIT |
| [Prosus vending-bench](https://github.com/ProsusAI/vending-bench) | A synthetic business world exposed as tools; results committed to the repo | Not about Skills | Apache 2.0 |

Data points for the memo: Vercel found its Skill never fired in 56% of cases, and AGENTS.md beat Skills ([post](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals)). A Towards Data Science study (Nov 2026) found a session-start hook raised firing from 15% to 62% ([post](https://towardsdatascience.com/a-session-start-hook-raised-claude-code-skill-firing-from-15-to-62/)). PagerDuty found that choosing between similar Skills was the failure point ([post](https://www.pagerduty.com/eng/evidence-over-anecdotes-running-a-b-tests-on-ai-agent-tooling/)).

---

## 10. Day-by-day plan (7 build days)

Mergewise's Skill is needed by day 5. Until then, a stand-in Skill is used.

| Day | Build | Done when |
|---|---|---|
| **1** | Market generator v1 (companies, contacts, pages, signal-event timelines, answer key). Agent SDK loop with `crm` and `enrich` MCP tools. One scoring task end to end. 20-run cost pilot | Agent scores 10 accounts; grader runs; cost per run known |
| **2** | `web.read`, `signals.*` and `outbox` tools (synthetic backend). Pick the personal pipeline and build its 30–50 company list. Tasks for steps 1–3 with oracles and graders. Vendor Anthropic's sales Skills. Commit `preregistration.md` | Steps 1–3 oracles pass, anti-oracles fail |
| **3** | Steps 4–5 tasks (CRM hygiene, funnel diagnosis). Zaki's 5 GTM Skills written from his Quill and Clay lessons. Placebo generator. Near-miss tasks | All tasks pass oracle; all 5 arms run on one task |
| **4** | Personal-mode backend: real job-board APIs, news, CSV import, review queue. **First real weekly run on Zaki's pipeline.** Harness stats: pass^k, Wilson, bootstrap, diagnosis, verdicts. First full Haiku run on steps 1–3 | `summary.json` with diagnoses for 3 Skills |
| **5** | Full run on all steps, Mergewise Skill swapped in, Sonnet check, full "GTM week" episodes | All results committed |
| **6** | Second personal run (logged). Viewer: leaderboard, diagnosis chart, side-by-side transcripts, email vote page. Send vote link to Clay contacts and the AI Club | Site live; votes coming in |
| **7** | Third personal run if dates allow. Findings memo (one page), personal-use log summary, README rewrite, 3-minute demo video, resume bullets with real numbers | Repo public, video recorded |

---

## 11. Demo script (3 minutes)

1. **(0:00) The hook.** "Anthropic ships 36 sales Skills for Claude. Do they make it better at sales? Nobody has checked. So I did."
2. **(0:20) The agent.** Show the GTM agent working a week in the synthetic market: scoring accounts, researching, drafting emails, cleaning the CRM, diagnosing the funnel.
3. **(0:50) The method.** "Medicine tests a drug against a sugar pill. Every Skill here is tested against a fake Skill of the same length that fires the same way."
4. **(1:20) The results.** Leaderboard plus the diagnosis chart. Name one Skill that clearly helped, one that was no better than placebo, and one that worked but rarely fired.
5. **(1:50) Why.** Open a failed outbound run: the placebo arm's generic opener next to the Skill arm's opener citing a real funding round.
6. **(2:15) The lesson.** One line from the memo, such as "Skills that encode specific rules (cite a signal, ≤120 words) beat Skills that describe a process."
7. **(2:35) I use it.** Show this Monday's real digest from personal mode (anonymised): three signals, the drafts, which ones Zaki sent, and his edit rate over the weeks it has run.
8. **(2:50) Close.** "This is how I'd help a customer prove their Skills work before they roll them out to 500 reps."

---

## 12. Draft resume bullets (fill in after the run)

**Placebo: GTM agent + Skill trials | Claude Agent SDK, MCP, Python, Next.js**
- Built a Claude Agent SDK agent that runs a GTM engineer's weekly loop (ICP scoring, account research, outbound, CRM hygiene, funnel diagnosis) on a synthetic B2B market with [N] graded tasks
- Run it weekly on the Lehigh AI Club and CSB sponsor pipeline with Clay-style signals (job postings, new hires, job changes, news); [N] signals acted on, [X]% of drafts sent without edits, [Y] meetings booked
- Ran placebo-controlled trials on [M] Skills, including Anthropic's sales plugin; found [X] no better than a length-matched sham, and Skills built from real GTM lessons cut policy violations [Y]% and raised signal-cited openers [Z] points

---

## 13. Risks

| Risk | Mitigation |
|---|---|
| Looks like criticising Anthropic's Skills | Frame as "measured, here's what works, here's an improved version." Credit the plugin. Report wins as prominently as misses |
| Anthropic Skills expect real connectors | They're connector-agnostic by design and fall back to files. Placebo's MCP tools give them a CRM and enrichment; document any step they can't do |
| Synthetic market feels fake | Use Petri-style realistic prompts; base signals and personas on real GTM patterns (not real data); show sample pages in the demo |
| Cost | Day-1 pilot, per-trial budget cap, Haiku for the full matrix |
| Too few human votes | Votes are a bonus layer; headline numbers are all deterministic |
| Mergewise slips | Stand-in CRM Skill until it's ready |
| Personal mode looks like spam automation | Small list, human approves every send, no LinkedIn scraping, and the README states the rules |
| Too few weeks of real use before Jan 3 | Start personal mode on day 4, report exactly how many runs happened, and keep running it after applying |
