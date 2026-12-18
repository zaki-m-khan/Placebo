# Placebo

Placebo is a Claude agent that does the weekly job of a GTM engineer. It watches a list of companies for buying signals, works out which ones are worth acting on, researches them, writes the first message and keeps the CRM clean. You read every draft before anything goes out.

I'm building it for myself, to run every week on a pipeline I actually work.

## What I use it for

I run the Lehigh AI Club, which has over 600 members, and the Computer Science and Business Association. We're always looking for companies to sponsor events and host student visits, and that search usually comes down to a spreadsheet and guesses about who to email and when.

Placebo watches about 40 of those companies. When something changes, like a new internship posting, a new university recruiter or a Lehigh alum who just got promoted, it decides whether that's a reason to reach out and drafts a note that opens with it. I send it, fix it or throw it out, and the agent keeps track. How often I send a draft without touching it is the most honest score this project has. That pipeline's data stays private, and only the totals end up here.

## Signals

Good outreach starts with a reason to reach out. Placebo watches for the same signals Clay does. New job postings, new hires, people changing jobs or getting promoted, and funding or other news.

A signal is only useful if it's fresh and relevant. A new recruiter who started last week is a great reason to write. A job post from five months ago isn't. A round of layoffs is a reason to wait. Placebo scores each signal before it acts, and the message it drafts is built around the signal itself, not a generic opener.

## Why it's called Placebo

Placebo runs on Claude Skills, small packs of instructions that teach Claude how to do a specific job. Anthropic gives away 36 of them for sales work alone. I wrote my own too, from what I learned doing outbound for a startup.

The hard part is knowing which ones actually help. When doctors test a new drug, they compare it to a sugar pill, because people often get better just from believing they took something. Skills have the same problem. Load any Skill and Claude has more to read and more reason to slow down, and sometimes that alone helps.

So before a Skill goes into the agent I run, it has to beat a fake one. The fake has the same name style, the same description and the same length, so Claude picks it up just as often. It just doesn't say anything useful. If a real Skill can't beat its fake, it doesn't make the cut.

## How a Skill earns its place

To test Skills fairly, Placebo runs the same work in a made-up market where the right answers are known. Every task runs five ways. With no Skill at all. With the fake. With the Skill, letting Claude decide whether to use it. With the Skill forced on every time. And with a rival Skill for the same job.

Comparing those runs tells you something a single score can't. Maybe the Skill is great but Claude rarely opens it, so the description needs work. Maybe Claude opens it every time and does no better than with the fake, so the instructions are the problem. Maybe it's actively making things worse. Each Skill gets a plain verdict you can act on.

## The practice market

The made-up market is a software category with about 300 companies and 600 people. Each company has a website, a hiring history and news, so the agent has something real to dig through. Hidden inside are the right answers. Some companies are a great fit and some are traps, like a competitor, an existing customer or a company that just had layoffs. Some contacts are duplicates.

The agent works through a normal week there.

1. Score 40 accounts against the ideal customer profile and decide whether each one gets a LinkedIn message or an email.
2. Write a one-page brief on the best five, without making anything up.
3. Draft first emails that follow the company's rules and open with something true and specific about that account.
4. Clean the CRM before anything goes out.
5. Figure out why LinkedIn outreach is underperforming this month.

Every step is checked against the answer key, including whether the agent acted on the right signals and ignored the stale ones. There's no AI judge deciding what counts as good. The only exception is email quality, which is voted on blind by real people who do this work.

## Where this came from

I spent the fall as a founder's associate at Quill, building its outreach CRM and its Clay outbound system. The best lesson was that emails opening with something specific to the person got replies three to four times as often as generic ones. Lessons like that are what a good Skill should hold. Placebo is where those lessons live now, and the testing is how I know they still hold up inside a Skill.

The CRM cleanup step uses a Skill from my other project, which turns a team's own merge rules into a tested Skill.

## Built with

The Claude Agent SDK runs the agent, with custom tools for the CRM, company data, signals and an outbox that never sends. The scoring is in Python, and a small Next.js site shows the leaderboard and lets you read any run side by side with its fake.

## Status

Placebo is being built right now. The full plan is in [docs/PLAN.md](docs/PLAN.md). Results, the leaderboard and setup instructions will show up here as they're ready, including the runs where Skills lost.

## Credit

The testing borrows ideas from people who got here first. [agent-skill-eval](https://github.com/tardigrde/agent-skill-eval), Anthropic's [skill-creator](https://github.com/anthropics/skills) and [SkillsBench](https://github.com/benchflow-ai/skillsbench) showed how to test Skills with and without. [tau2-bench](https://github.com/sierra-research/tau2-bench) showed how to measure whether an agent succeeds every time, not just once. The sales Skills come from Anthropic's [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins).

## License

MIT. See [LICENSE](LICENSE).
