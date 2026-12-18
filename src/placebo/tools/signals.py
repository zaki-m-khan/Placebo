"""Signal monitors, shaped like Clay Signals.

Account signals read a company domain. People signals read a person id.
A watch saves a list, a cadence and filters, and every run appends rows to the
signal_events table with the source, date and a link.
"""

from claude_agent_sdk import tool

SIGNAL_TYPES = ["job_postings", "new_hires", "job_change", "promotions", "news"]
CADENCES = ["daily", "weekly", "biweekly", "monthly", "quarterly"]


@tool("signals_job_postings", "New roles a company opened, with title, team and date", {"domain": str, "since_days": int})
async def job_postings(args):
    raise NotImplementedError


@tool("signals_new_hires", "People who joined a company in the last 90 days", {"domain": str})
async def new_hires(args):
    raise NotImplementedError


@tool("signals_job_change", "Whether a contact moved to a new company", {"person_id": str})
async def job_change(args):
    raise NotImplementedError


@tool("signals_promotions", "Whether a contact was promoted in place", {"person_id": str})
async def promotions(args):
    raise NotImplementedError


@tool("signals_news", "Funding, launches, layoffs and acquisitions for a company", {"domain": str, "since_days": int})
async def news(args):
    raise NotImplementedError


@tool("signals_feed", "New signal events since the last digest, across every watch", {})
async def feed(args):
    raise NotImplementedError
