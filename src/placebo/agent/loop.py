"""The GTM agent, built on the Claude Agent SDK.

Skills load from the workspace's .claude/skills folder through the SDK's normal
discovery, so whether a Skill fires here is whether it fires for a real user.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class AgentConfig:
    model: str
    workspace: Path            # fresh per run; holds .claude/skills for this arm only
    allowed_skills: list[str]  # passed to the SDK's `skills` option
    max_turns: int = 40


async def run(prompt: str, config: AgentConfig, market) -> "Transcript":
    """Run one ask through the agent with the market's tools mounted.

    Builds ClaudeAgentOptions(cwd=workspace, setting_sources=["project"],
    skills=allowed_skills, mcp_servers={"gtm": market.tools()}), streams every
    message to a JSONL transcript, and returns it.
    """
    raise NotImplementedError
