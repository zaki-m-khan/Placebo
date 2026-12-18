"""Read a company's pages. In the practice market this is a fixed corpus, so every
fact the agent uses can be checked against the source."""

from claude_agent_sdk import tool


@tool("web_read", "Read a page from a company's website", {"url": str})
async def web_read(args):
    raise NotImplementedError
