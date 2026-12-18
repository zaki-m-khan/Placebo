"""The practice market: a seeded, made-up software category.

About 300 companies and 600 people. Every company has pages, an enrichment record
and a timeline of signal events. The answer key holds what a good GTM engineer
would conclude: true ICP fit, right persona, disqualifiers, duplicates, and which
signals deserved action.
"""

from dataclasses import dataclass


@dataclass
class Market:
    seed: int

    def generate(self) -> None:
        """Write companies, contacts, pages, signal timelines and the answer key."""
        raise NotImplementedError

    def tools(self):
        """Return the MCP server with every tool bound to this market's data."""
        raise NotImplementedError
