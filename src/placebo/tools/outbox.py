"""Drafts only. Nothing in Placebo can send an email or a message.

A person reviews each draft and marks it sent as written, sent after edits, or dropped.
That choice, and the size of any edit, is logged.
"""

from claude_agent_sdk import tool


@tool("outbox_draft", "Save a draft email or LinkedIn note for review", {"contact_id": str, "channel": str, "subject": str, "body": str, "signal_id": str})
async def draft(args):
    raise NotImplementedError
