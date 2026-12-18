"""Company and person lookups in the style of a Clay enrichment: firmographics,
team size, tech stack, hiring, recent news."""

from claude_agent_sdk import tool


@tool("enrich_company", "Firmographics, headcount, tech stack and hiring for a domain", {"domain": str})
async def enrich_company(args):
    raise NotImplementedError


@tool("enrich_person", "Title, team, tenure and history for a person", {"person_id": str})
async def enrich_person(args):
    raise NotImplementedError
