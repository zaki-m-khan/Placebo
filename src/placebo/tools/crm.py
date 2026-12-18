"""CRM tools over SQLite: accounts, contacts, activities, owners."""

from claude_agent_sdk import tool


@tool("crm_search", "Find accounts or contacts by name, domain or filter", {"query": str})
async def crm_search(args):
    raise NotImplementedError


@tool("crm_update", "Update fields on an account or contact", {"id": str, "fields": dict})
async def crm_update(args):
    raise NotImplementedError


@tool("crm_merge", "Merge two contact records, keeping the survivor's id", {"survivor": str, "duplicate": str})
async def crm_merge(args):
    raise NotImplementedError


@tool("crm_log", "Log an activity (email drafted, LinkedIn note, call) against a contact", {"contact_id": str, "kind": str, "note": str})
async def crm_log(args):
    raise NotImplementedError
