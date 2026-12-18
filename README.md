# Placebo

**An open-source harness that answers one question: does this Claude Skill actually make the agent better?**

[Agent Skills](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills) let you package instructions, scripts, and resources that Claude loads when a task calls for them. Writing a Skill is easy. Knowing whether it helps, whether it fires at the right time, and whether one version beats another is not. Placebo runs controlled, repeated experiments so those questions get answered with data instead of vibes. The name comes from the method: every Skill is measured against a placebo, the same model on the same tasks with no Skill loaded.

---

## What it does

- Runs **fixed task suites** under three conditions on the same model:
  - **No Skill** (baseline)
  - **Skill A**
  - **Skill B**
- Repeats every task **k times** and reports **pass^k**, the probability that the agent succeeds on all k attempts, so a Skill that is right sometimes doesn't look as good as one that is right every time.
- Measures **trigger accuracy**: does the Skill load when it should, and stay out of the way when it shouldn't?
- Tracks **tokens, wall-clock time, and variance** alongside success.
- Publishes a **leaderboard** and a **transcript viewer** focused on failed runs, so you can see *why* a Skill lost, not just that it did.

---

## Task suites

Each suite contains tasks with a deterministic grader that checks the end state (a file, a record set, a test run), not the agent's prose.

| Suite | Example task | Graded on |
|---|---|---|
| Spreadsheet fixes | Repair broken formulas and normalize a messy column | Cell values and formulas match the expected workbook |
| CRM updates | Apply a batch of contact changes under stated rules | Final records match the answer key |
| Policy-following writing | Draft a customer reply that follows a style and compliance policy | Rubric checks for required and forbidden content |
| Code edits with tests | Make a change to a small repo | Hidden test suite passes |

Every suite also includes **negative tasks**, where the Skill is irrelevant, to measure false triggers.

---

## How it works

```
             ┌──────────────┐
 Suite ────▶ │   Runner     │──▶ Condition: none | Skill A | Skill B
             │  (k trials)  │──▶ Same model, same prompts, same seeds where possible
             └──────┬───────┘
                    ▼
             ┌──────────────┐
             │   Graders    │──▶ pass/fail per trial, trigger events, tokens, latency
             └──────┬───────┘
                    ▼
             ┌──────────────┐
             │  Results DB  │──▶ pass^k, trigger precision/recall, cost, variance
             └──────┬───────┘
                    ▼
        Leaderboard + failed-run transcript viewer
```

1. **Runner** (Python) calls the Claude API with the Skill mounted or absent, executing each task k times per condition.
2. **Graders** check final artifacts and log whether the Skill was invoked.
3. **Aggregator** computes per-suite and overall metrics with confidence intervals.
4. **Viewer** (TypeScript) renders the leaderboard and lets you step through failed transcripts side by side across conditions.

---

## Metrics

| Metric | Definition |
|---|---|
| Success rate | Fraction of trials that pass the grader |
| pass^k | Fraction of tasks where all k trials pass |
| Trigger recall | Skill fired on tasks where it should |
| Trigger precision | Skill fired only on tasks where it should |
| Tokens / task | Input + output tokens, mean and spread |
| Time / task | Wall-clock time per trial |
| Variance | Spread of success across repeated trials |

### Results

| Suite | Condition | Success | pass^k | Trigger recall | Trigger precision | Tokens | Time |
|---|---|---|---|---|---|---|---|
| Spreadsheet fixes | No Skill / A / B | | | | | | |
| CRM updates | No Skill / A / B | | | | | | |
| Policy-following writing | No Skill / A / B | | | | | | |
| Code edits with tests | No Skill / A / B | | | | | | |

---

## Findings memo

The repo includes a findings memo (`docs/findings.md`) that summarizes which Skill design choices improve reliability, for example how description wording affects triggering, whether bundling scripts beats prose instructions, and how Skill length trades off against token cost.

---

## Repository layout

```
placebo/
├── harness/      # Python runner, graders, aggregation
├── suites/       # Task suites with graders and negative tasks
├── skills/       # Skill variants under test (A/B pairs)
├── viewer/       # TypeScript leaderboard + transcript viewer
├── docs/         # Methodology and findings memo
└── tests/
```

---

## Quickstart

```bash
git clone https://github.com/zaki-m-khan/placebo.git
cd placebo

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...

# Compare two Skill variants on one suite, 5 trials each
python -m harness run --suite crm-updates \
  --skill-a skills/crm-rules-v1 --skill-b skills/crm-rules-v2 --k 5

# View the leaderboard and failed transcripts
cd viewer && npm install && npm run dev
```

## Adding your own Skill or suite

- **Skill:** drop a Skill folder (with its `SKILL.md`) into `skills/` and reference it with `--skill-a` / `--skill-b`.
- **Suite:** add a folder under `suites/` with task definitions, fixtures, and a grader that checks end state.

## License

MIT. See [LICENSE](LICENSE).
