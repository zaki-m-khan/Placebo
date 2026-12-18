# Placebo

Placebo is a Claude agent that does the weekly job of a GTM engineer. It watches a list of companies for buying signals, works out which ones are worth acting on, researches them, writes the first message and keeps the CRM clean. A person reads every draft before anything goes out.

It's set up for a real pipeline. I run the Lehigh AI Club, which has over 600 members, and the Computer Science and Business Association. We're always looking for companies to sponsor events and host student visits. Placebo watches those companies, and when something changes, like a new internship posting, a new university recruiter or a Lehigh alum who just got promoted, it decides whether that's a reason to reach out and drafts a note that opens with it.

## Signals

Good outreach starts with a reason to reach out. Placebo watches for the same kinds of signals Clay does. New job postings, new hires, people changing jobs or getting promoted, and funding or other news. Each watch has a list, a schedule and filters, and every new event lands in one feed.

A signal is only useful if it's fresh and relevant. A new recruiter who started last week is a great reason to write. A job post from five months ago isn't. A round of layoffs is a reason to wait. Placebo scores each signal before it acts, and the message it drafts is built around the signal itself, not a generic opener.

Every Monday it writes a digest with the week's signals, what it decided about each one and the drafts waiting for review. You send a draft as written, fix it or throw it out, and Placebo keeps track. How often a draft goes out untouched is the most honest score the agent gets.

## Why it's called Placebo

Placebo runs on Claude Skills, small packs of instructions that teach Claude how to do a specific job. Anthropic gives away 36 of them for sales work alone. There are five more in this repo, written from what I learned doing outbound at a startup.

The hard part is knowing which ones actually help. When doctors test a new drug, they compare it to a sugar pill, because people often get better just from believing they took something. Skills have the same problem. Load any Skill and Claude has more to read and more reason to slow down, and sometimes that alone helps.

So before a Skill goes into the agent, it has to beat a fake one. The fake has the same name style, the same description and the same length, so Claude picks it up just as often. It just doesn't say anything useful. If a real Skill can't beat its fake, it doesn't make the cut.

## How a Skill earns its place

Skills are tested in a made-up market where the right answers are known. Every task runs five ways. With no Skill at all. With the fake. With the Skill, letting Claude decide whether to use it. With the Skill forced on every time. And with a rival Skill for the same job.

Comparing those runs tells you something a single score can't. Maybe the Skill is great but Claude rarely opens it, so the description needs work. Maybe Claude opens it every time and does no better than with the fake, so the instructions are the problem. Maybe it's making things worse. Each Skill gets a plain verdict you can act on.

## The practice market

The made-up market is a software category with about 300 companies and 600 people. Each company has a website, a hiring history and news, so the agent has something real to dig through. Hidden inside are the right answers. Some companies are a great fit and some are traps, like a competitor, an existing customer or a company that just had layoffs. Some contacts are duplicates, and plenty of signals are stale or beside the point.

The agent works through a normal week there.

1. Sort the week's signals into reach out now, nurture, note it in the CRM, wait or ignore.
2. Score 40 accounts against the ideal customer profile and pick LinkedIn or email for each.
3. Write a one-page brief on the best five, without making anything up.
4. Draft first messages that follow the outreach rules and open with something true and specific about that account.
5. Clean the CRM before anything goes out.
6. Figure out why LinkedIn outreach is underperforming this month.

Every step is checked against the answer key, so no AI judge decides what counts as good. The one exception is how good an email reads, which is voted on blind by people who do this work.

## Using it

```bash
pip install -e .
cp .env.example .env                                   # add your Anthropic key

placebo digest --config config/club.yaml                # check signals and draft this week's messages
placebo review                                          # send, edit or drop each draft

placebo week --market synthetic --arm zaki              # run a full week in the practice market
placebo trial --task tasks/outbound --k 5               # test Skills against their fakes
placebo report results/<run_id>                         # see the verdict for each Skill
```

Your own watch list, profile and rules live in `config/`. Start from the example files there. Anything about a real pipeline stays in `data/personal/` and `config/club.yaml`, which git ignores.

## What's in the repo

```
placebo/
├── src/placebo/
│   ├── agent/        the Claude Agent SDK loop and its system prompt
│   ├── tools/        CRM, company lookups, signals, web pages, and an outbox that never sends
│   ├── market/       the practice market, and the personal one fed by public job boards and news
│   ├── trials/       the five test arms, the fake Skill maker, and the scoring
│   ├── grading/      one grader per step, all checked against the answer key
│   ├── digest.py     the Monday digest
│   └── cli.py
├── skills/
│   ├── zaki/         signal triage, ICP scoring, account research, outbound copy, funnel diagnosis
│   ├── anthropic/    Anthropic's sales Skills, pinned to one version
│   ├── placebo/      the fakes
│   └── neighbours/   everyday Skills installed in every test so Skills compete like they do for real
├── tasks/            each step of the week, with a right answer and a wrong one the grader must catch
├── config/           example watch list, ideal customer profile and outreach rules
├── data/             the generated practice market (your real pipeline stays local)
├── results/          every test run, kept so the numbers can be checked
├── scripts/          pin Anthropic's Skills, schedule the weekly digest
├── viewer/           leaderboard, side by side runs, the digest and the blind email vote
├── docs/             how testing works, the hypotheses, and the findings memo
└── tests/
```

## Where this came from

I spent the fall as a founder's associate at Quill, building its outreach CRM and its Clay outbound system. The best lesson was that messages opening with something specific to the person got replies three to four times as often as generic ones. Lessons like that are what a good Skill should hold, and Placebo is where they live now.

The CRM cleanup step uses a Skill from my other project, which turns a team's own merge rules into a tested Skill.

## Built with

The Claude Agent SDK runs the agent, with custom tools for the CRM, company data, signals and the outbox. Job postings come straight from the public Greenhouse, Lever and Ashby job boards. Scoring and stats are in Python, and a small Next.js site shows the leaderboard, the weekly digest and any run side by side with its fake.

## Credit

The testing borrows ideas from people who got here first. [agent-skill-eval](https://github.com/tardigrde/agent-skill-eval), Anthropic's [skill-creator](https://github.com/anthropics/skills) and [SkillsBench](https://github.com/benchflow-ai/skillsbench) showed how to test Skills with and without. [tau2-bench](https://github.com/sierra-research/tau2-bench) showed how to measure whether an agent succeeds every time, not just once. The sales Skills come from Anthropic's [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), and the signal types follow [Clay's](https://university.clay.com/docs/signals).

## License

MIT. See [LICENSE](LICENSE).
