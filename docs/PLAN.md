# Placebo: build plan

*Plan written 2026-12-18. Nothing is built yet. Target: about 7 build days, finished before the Anthropic Associate Applied AI application deadline (about Jan 3, 2027).*

---

## 1. The short version

The README describes a harness that runs a task with no Skill, Skill A and Skill B, k times each, and reports pass^k, trigger rate, tokens and time. **That tool already exists, more than once.** [agent-skill-eval](https://github.com/tardigrde/agent-skill-eval) (MIT, v0.24, Dec 14 2026) does exactly that across Claude Code, Codex and OpenCode, with containers, pass^k and Wilson intervals. Anthropic's own [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) has with/without benchmarking, a blind comparator and a trigger-tuning loop. [SkillsBench](https://arxiv.org/abs/2602.12670) published the big with/without study (84 tasks, 7,308 runs). Building a fourth one would read as "followed a tutorial."

So Placebo should keep its name and its runner, but change the question it answers. Everyone else asks **"does the Skill help?"** Placebo asks **"why does it help, or why doesn't it?"** and answers with the thing its name promised: a real placebo arm.

**The new pitch:** *Placebo runs controlled trials on Claude Skills for business work. Every Skill is tested against a length-matched sham Skill, so you can tell whether the gain came from the Skill's content, from it simply loading, or from extra context. Then it tells you which part to fix: the description, the body, or nothing.*

Three things make it different from all the prior art I read:

1. **A sham Skill arm (the actual placebo).** SkillsBench names this as an open limitation ("gains might partly reflect extra context length rather than procedural structure"). agent-skill-eval's own plan.md lists a "description-only placebo arm" as explicitly *not built*. Nobody I found ships it.
2. **A diagnosis, not just a score.** Five arms let Placebo split a Skill's effect into *did it fire* and *did it help once it fired*, so the output is "your description is the problem" or "your instructions are the problem." That is the advice an Applied AI engineer gives a customer.
3. **Business tasks, not coding tasks.** Every public Skill benchmark is mostly code, terminals and dev tooling. Applied AI customers are sales, ops, finance and support teams. Placebo's suites are GTM and RevOps work Zaki has done for real at Quill, Clay and EY, graded on end state.

---

## 2. Prior art: what I read, what to borrow, what's missing

I cloned and read the code of each repo below (Dec 18, 2026).

| Project | What it is | Architecture (from the code) | Borrow | Gap Placebo fills | License |
|---|---|---|---|---|---|
| **agent-skill-eval** (tardigrde) | The closest competitor. Runs each eval with and without one Skill through real agent CLIs | Python CLI. `harbor` backend = one Docker container per trial with a separate verifier; `native` backend unisolated. `evals.json` cases, deterministic state-diff checks plus an LLM judge, pass^k with Wilson CIs, bootstrap deltas, HTML report | The warning that unisolated runs leak (the agent can read the Skill from disk in the no-Skill arm). Wilson intervals. Case tags like `skill_effect` | One Skill vs. none (or iteration vs. iteration). No sham arm (its plan.md defers it), no forced-load arm, no effect decomposition, no business task suites, no cross-Skill leaderboard | MIT |
| **skill-creator** (Anthropic, `anthropics/skills`) | The official Skill authoring loop with evals | `run_eval.py` writes a temporary command file holding only the description, runs `claude -p` with streaming, and checks whether the **first** tool call is Skill/Read on it. `run_loop.py` 60/40 train/test split, 3 runs per query, improve description, pick best by test score. `aggregate_benchmark.py` mean ± stddev and a delta. Agents: grader, blind comparator, analyzer | Stream-event trigger detection. Near-miss negative prompts ("don't make negatives obviously irrelevant"). Train/test split for description tuning. The analyzer's idea of flagging "non-discriminating" assertions | Trigger is tested with a fake one-line Skill body and no neighbouring Skills, so it can't see competition between Skills. Stats are mean ± stddev, no pass^k or CIs. Built for one author iterating, not for comparing Skills | Apache 2.0 |
| **SkillsBench** (benchflow-ai) | The academic benchmark: 87 tasks, no Skills / curated / self-generated | Each task = `task.md`, `environment/` (Dockerfile plus `skills/`), `oracle/solve.sh`, `verifier/test_outputs.py`. Binary pytest verifiers, 5 trials per task. Runs on Modal or Docker | Task layout with an oracle that must pass first. Binary verifiers. Their findings as hypotheses to re-test (2–3 Skills beat 4+, compact beats comprehensive) | Mostly technical domains. Measures "Skills vs. none", not why. Names the context-length confound but doesn't control for it | Apache 2.0 |
| **LangChain skills-benchmarks** | Tests how Skill *design* changes Claude Code's behaviour | Tasks decoupled from "treatments" (YAML); `skills/noise/` holds distractor Skills; pytest + Docker; LangSmith traces | Treatments-as-config. Distractor Skills for interference. Their finding that ~20 similar Skills cause wrong picks where 12 don't | Tied to LangChain's own libraries. No sham control | MIT |
| **Superpowers** (obra) | Engineering method shipped as Skills, plus a session-start hook | `tests/` drive `claude -p` and grep the output (`assert_contains`, `assert_order`). "Pressure scenarios" try to make the agent break a rule | Pressure scenarios as a task type. It's also the best public "method" Skill to put on the leaderboard | Tests are pass/fail checks for its own Skills, not a comparison tool | MIT |
| **Bloom** (Anthropic safety-research) | One behaviour description becomes a generated eval suite | Four stages: understanding, ideation (with `variation_dimensions`), rollout, judgment (samples the judge several times and averages) | Use ideation + variation dimensions to generate near-miss trigger prompts and task variants instead of writing all of them by hand | Safety behaviours, no notion of Skills | MIT |
| **Petri** (Anthropic / Meridian) | Auditor agent probes a target model; judge scores transcripts | Built on inspect-ai. Has a "realism approver" that blocks auditor actions that would look fake to the target | The realism idea: task prompts should read like real requests, so the agent doesn't act differently because it smells a test | Alignment auditing, not Skills | MIT |
| **tau2-bench** (Sierra) | Customer-service agent benchmark that introduced pass^k | `pass_hat_k = C(successes, k) / C(trials, k)`. The environment evaluator compares the final database to a gold database | The exact pass^k estimator and the "grade the final database, not the chat" pattern | Not about Skills | MIT |
| **inspect-ai** (UK AISI) | General eval framework | Has a `pass_k` reducer and a `skill()` tool | Its `pass_k` reducer to cross-check my numbers | Its `skill()` tool *re-implements* Claude Code's Skill prompt, so trigger results wouldn't match the real Agent SDK. That's why Placebo should run on the real SDK | MIT |
| **BalatroBench / BalatroLLM** (coder) | LLM plays Balatro; strategies are swappable prompt templates on fixed seeds | Each strategy is a folder with `manifest.json` (name, author, version, tags) and a Jinja template; a separate analyzer turns run logs into a static leaderboard site | Strategy-as-a-folder with a manifest is the right shape for Skill submissions. Static-site leaderboard | Games, not Skills | MIT |
| **Prosus vending-bench** | Open-source vending business sim over MCP tools | Python sim, Harbor task format, results committed to the repo | Publishing raw results in the repo so anyone can check them | Not about Skills | Apache 2.0 |

Other data points to cite in the memo (not code to reuse):
- **Vercel (Jan 27, 2026):** the Skill was never invoked in 56% of cases; default Skill +0pp, Skill with an explicit "use it" instruction +26pp, AGENTS.md docs index +47pp. [post](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals)
- **Serhii Romanov, Towards Data Science (Nov 10, 2026):** 1,872 `claude -p` runs; pushy descriptions added only +5pp on indirect prompts; a Superpowers-style session-start hook raised firing from 15% to 62%. Pre-registered hypotheses. [post](https://towardsdatascience.com/a-session-start-hook-raised-claude-code-skill-firing-from-15-to-62/)
- **PagerDuty (Aug 2026):** one unified standards Skill vs. several domain Skills, 15 seeds × 3 runs; selection between similar Skills was the failure point. No code released. [post](https://www.pagerduty.com/eng/evidence-over-anecdotes-running-a-b-tests-on-ai-agent-tooling/)
- **Anthropic (Mar 3, 2026):** skill-creator gained evals, benchmarks and blind A/B. [post](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills)

**What the field has not done**, and Placebo will: control for "any Skill at all" with a sham, separate firing from content with a forced-load arm, and run any of this on business work.

---

## 3. What makes it Zaki's

- **The tasks are his job history.** Suites come straight from work he has done: Quill's CRM migration (702 rows into 289 people and 234 companies), deduping lists against a send list, Clay list scoring, outbound copy rules, pipeline spreadsheets. In an interview: "I wrote these tasks from things I actually had to do."
- **It measures his other project.** Mergewise turns an admin's answers into a merge-rule Skill. Placebo is the proof that Skill works: the headline row of the leaderboard.
- **EY eval work, scaled up.** At EY he built a ground-truth eval set and lifted RAG accuracy from 96% to 99.4%. Placebo is the same discipline with stronger methods (state-based grading, pass^k, controls).
- **Customer-discovery instinct.** The diagnosis output ("fix your description" vs. "fix your body") is what an Applied AI engineer says to a customer whose Skill isn't working.
- **Optional: the Lehigh AI Club bake-off.** 600+ members could submit Skills for one suite, so the leaderboard has real outside entries, BalatroBench style. This is the one scope question for Zaki (see section 10).

---

## 4. The experiment design (the core idea)

Every task runs under five arms, same model, same workspace, same prompt:

| Arm | What's on disk | What it isolates |
|---|---|---|
| **0. Bare** | No Skill anywhere in the workspace | Baseline |
| **P. Placebo** | A sham Skill: same name style, same description (so it fires the same way), body of the same token length with generic, correct-sounding but task-irrelevant advice | The effect of "a Skill loaded and context got longer" |
| **A. Skill A** | Skill A, model decides whether to load it | Real-world effect, including trigger misses |
| **A!. Skill A forced** | Skill A, loaded for sure (prompt dispatched as `/skill-a …` or body put in context) | What the content is worth when it always fires |
| **B. Skill B** | A second Skill (another version or another author) | Head-to-head |

Optional sixth arm for the memo: **Inline**, the same text placed in CLAUDE.md instead of a Skill (tests Vercel's AGENTS.md finding on business tasks).

**The decomposition.** For each Skill, Placebo reports:

- **Content effect** = success(A!) − success(P). What the instructions themselves add, with "a Skill fired" held constant.
- **Context effect** = success(P) − success(0). What any loaded Skill does (can be negative: distraction).
- **Trigger loss** = success(A!) − success(A). What you lose because the model doesn't load it every time.

Then a plain-language verdict:

| Pattern | Verdict |
|---|---|
| Big trigger loss, positive content effect | "Your Skill works. Your description is the problem." |
| Small content effect (A! ≈ P) | "Claude does this fine without your instructions. The Skill is placebo." |
| Negative content effect | "Your Skill is making things worse." |
| False triggers on negative tasks | "Your description is too broad." |

**Neighbourhood.** Every arm runs with the same set of ~10 realistic neighbour Skills installed (Anthropic's public docx/xlsx/pdf/pptx Skills, Superpowers, a few others). Trigger accuracy in an empty room is misleading; LangChain and the TDS study both found that competition between Skills is where it breaks.

**Pre-registration.** Before running the full matrix, commit `docs/preregistration.md` with the hypotheses and thresholds (borrowed from the TDS study). This one move makes the findings credible.

---

## 5. Architecture

```
suites/<suite>/<task>/          task.toml, prompt.md, fixtures/, grader.py, oracle/
skills/<skill>/                 SKILL.md + manifest.json (author, version, target suite)
skills/_placebo/                generator for length-matched shams
skills/_neighbours/             fixed set of distractor Skills
        │
        ▼
harness/build.py   → one fresh temp workspace per trial: fixtures + .claude/skills for that arm ONLY
harness/run.py     → Claude Agent SDK query(): cwd=workspace, setting_sources=["project"],
                     skills=[allowed names], max_turns, per-trial budget cap; streams every message to JSONL
harness/detect.py  → trigger = a Skill tool_use naming the target (plus Read of its SKILL.md as fallback)
harness/grade.py   → task grader on the final workspace state (DB rows, xlsx cells, files) → pass/fail + evidence
harness/stats.py   → success, pass^k (tau2 estimator), Wilson CIs, paired bootstrap for deltas,
                     trigger precision/recall, tokens, cost, time, decomposition + verdict
        │
        ▼
results/<run_id>/*.jsonl, summary.json   (committed, so anyone can check)
viewer/  (Next.js static export)  leaderboard · per-Skill decomposition chart · side-by-side transcripts of failed runs
docs/    preregistration.md · methodology.md · findings.md
```

Key choices and why:

- **Claude Agent SDK, not inspect-ai or raw Messages API.** Skill discovery, the `skills` allowlist and the Skill tool are the real ones Claude Code uses, so trigger numbers match what a customer sees. inspect-ai's `skill()` tool is a re-implementation.
- **The no-Skill arm has no Skill on disk.** The SDK docs say an unlisted Skill "stays reachable through Read and Bash"; agent-skill-eval hit this leak. So each arm gets its own workspace instead of just changing the allowlist.
- **Isolation = fresh temp directory + no network tools**, which is enough for these file/SQLite tasks. Docker/Harbor is a stretch goal, not week one.
- **Deterministic graders only for the headline numbers.** The writing suite uses checkable rules (required disclosures present, banned claims absent, length, merge fields filled) rather than an LLM judge. Any LLM-judged extra is reported separately.
- **Every task ships an oracle** that must pass its own grader before any model run (SkillsBench rule), so a broken task can't masquerade as a bad Skill.
- **Models:** Haiku 5.5 for the full matrix (cheap, and SkillsBench found small models gain most from Skills), Sonnet 5.5 on a subset to check the findings hold. Exact model IDs and costs get checked on day 1.

---

## 6. Task suites

Four suites, about 12 tasks each: roughly 8 where the Skill applies and 4 negatives (near-misses that share words with the Skill but need something else). Each task is graded on end state.

| Suite | Example tasks | Graded on | Skills under test |
|---|---|---|---|
| **CRM hygiene** (reuses Mergewise data) | Dedupe a 300-contact SQLite CRM under stated rules; reassign owners; suppress contacts already on a send list. Negative: "summarise this account's history" | Final rows vs. answer key: false merges, missed merges, wrong survivors | Mergewise merge-rule Skill (headline), a generic "data cleaning" Skill, placebo |
| **Pipeline spreadsheets** | Repair broken formulas in a pipeline xlsx; normalise stage names; compute weighted pipeline. Negative: "make a chart of this" | Cell values and formulas match the expected workbook | Anthropic's xlsx Skill vs. a short RevOps-spreadsheet Skill Zaki writes |
| **Outbound under policy** | Draft 5 cold emails from a lead list following a compliance + brand policy (unsubscribe line, no pricing claims, ≤120 words, merge fields filled, persona-specific opener). Negative: "reply to this customer's support ticket" | Rule checks per email (regex and field checks), not a judge | A "rules list" Skill vs. a "worked examples" Skill (method vs. knowledge test) |
| **List scoring** (Clay-style) | Score 40 accounts against an ICP rubric and route each to LinkedIn or email; flag competitors. Negative: "find me 10 more companies like these" | Scores and routes match the key within tolerance | Prose rubric Skill vs. Skill with a bundled `score.py` (scripts vs. prose test) |

Suite design borrows: Petri's realism (prompts written like a real Slack ask, not "Task 7"), Superpowers' pressure scenarios (one task per suite adds a time-pressure line like "need this in 5 min, skip the checks"), Bloom's variation dimensions to generate near-miss negatives.

---

## 7. Metrics

| Metric | Definition |
|---|---|
| Success | Share of trials that pass the grader, with a 95% Wilson interval |
| pass^k | Share of tasks where all k trials pass, using `C(c,k)/C(n,k)` (tau2) |
| Content / context / trigger-loss effects | Differences between arms (section 4), with paired bootstrap intervals over tasks |
| Trigger recall | Share of should-fire trials where the target Skill loaded |
| False-trigger rate | Share of negative-task trials where it loaded anyway |
| Wrong-Skill rate | Share of trials where a neighbour Skill loaded instead |
| Tokens, cost, time | Median and p90 per trial, plus **cost per successful task** |
| Flakiness | Tasks where the same arm both passed and failed across trials |

Defaults: k = 5 trials per task per arm. Full matrix ≈ 48 tasks × 5 arms × 5 trials = 1,200 runs on Haiku, plus a 300-run Sonnet check. Day 1's pilot measures cost per run before committing.

---

## 8. Day-by-day plan (7 build days)

Mergewise's Skill needs to exist by day 5. If it isn't ready, Placebo uses a hand-written stand-in and swaps it in later.

| Day | Build | Done when |
|---|---|---|
| **1** | Repo skeleton. Agent SDK runner: per-trial workspace, Skill install per arm, JSONL transcript, trigger detection, token/cost/time capture. One toy task end to end. 20-run pilot to measure cost and time | `python -m harness run --suite toy --arms 0,A --k 2` writes results; cost per run known |
| **2** | CRM hygiene suite (12 tasks with oracles and graders) from synthetic data; pipeline spreadsheet suite. `preregistration.md` committed | All oracles pass; graders have unit tests |
| **3** | Outbound and list-scoring suites. Placebo generator (length-matched sham with the same description). Neighbour Skill set. Forced-load arm | 48 tasks pass oracle; 5 arms run on one task |
| **4** | `stats.py`: pass^k, Wilson, bootstrap, decomposition, verdict. First full Haiku matrix on 2 suites | `summary.json` with the decomposition for 2 Skills |
| **5** | Full matrix on all 4 suites, including the Mergewise Skill. Sonnet subset. Fix flaky tasks found by the analyzer pass | All runs committed under `results/` |
| **6** | Viewer: leaderboard, decomposition bar chart per Skill, side-by-side failed transcripts (A vs. P vs. 0 on the same task) | Static site deploys |
| **7** | `findings.md` memo (one page), README rewrite, 3-minute demo video, resume bullet with real numbers | Repo public, video recorded |

If the club bake-off is in: send the call for Skills on day 2 for the outbound suite only, close submissions on day 5, run them on day 5–6.

---

## 9. Demo script (3 minutes)

1. **(0:00) The question.** "Teams are shipping Claude Skills. Ask them if their Skill works and they'll say it feels better. Placebo answers with a controlled trial."
2. **(0:20) The twist.** Show the five arms. "Medicine doesn't test a drug against nothing. It tests it against a sugar pill. Placebo gives every Skill a sugar pill: a fake Skill of the same length that fires the same way."
3. **(0:50) Live run.** Run the Mergewise Skill on the CRM suite. Leaderboard fills in.
4. **(1:20) The diagnosis.** Open the decomposition chart for two Skills side by side. One: "content effect +X, trigger loss Y: fix the description." The other: "A! ≈ placebo: this Skill does nothing Claude didn't already do."
5. **(1:50) Why it lost.** Click a failed run; transcripts of A and placebo side by side on the same task, with the wrong merge highlighted.
6. **(2:20) The finding.** One chart from the memo, such as "Skills that bundle a script beat prose rubrics by X points on list scoring" or "N of M public Skills were indistinguishable from placebo."
7. **(2:45) Close.** "Mergewise is the agent. Placebo is the proof its Skill works, and the tool any customer can use to prove theirs."

---

## 10. Open question for Zaki

**Lehigh AI Club bake-off: in or out?** In: real outside Skill submissions make the leaderboard and memo far more credible, and it's a story only Zaki can tell. Risk: winter break, so submissions may be thin. Recommendation: run it light, for the outbound suite only, with public Skills as the fallback so the project doesn't depend on it.

Smaller choices I've made and you can override: Haiku 5.5 for the main matrix; viewer as a Next.js static site; Docker isolation left as a stretch goal.

---

## 11. Draft resume bullets (fill in after the run)

**Placebo | Claude Agent SDK, Python, Next.js**
- Built an open-source harness that runs placebo-controlled trials on Claude Agent Skills across [N] business tasks and [M] Skills with k=[5] repeated runs, separating each Skill's content effect from trigger misses and added context
- Found [X of Y] public Skills were indistinguishable from a length-matched sham; showed the Mergewise merge-rule Skill cut false merges [Z] points over placebo, and published the method and findings

---

## 12. Risks

| Risk | Mitigation |
|---|---|
| Cost overruns | Day-1 pilot measures cost per run; a per-trial budget cap; Haiku for the full matrix |
| Sham isn't convincing (reviewers say it's too easy or too harmful) | Publish the placebo generator and two example shams; report placebo vs. bare so readers can see it's roughly neutral |
| Forced-load arm differs from natural loading in subtle ways | Report both dispatch methods on one suite and note the gap |
| Graders too lenient | Oracle must pass, and a deliberately wrong "anti-oracle" must fail, for every task |
| Mergewise slips | Stand-in Skill; swap in when ready |
| Looks like agent-skill-eval | README leads with the placebo arm and decomposition, credits agent-skill-eval, SkillsBench and skill-creator by name |
