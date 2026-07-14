from __future__ import annotations

import os

from google.adk.agents import Agent


def lookup_ticket(ticket_id: str) -> dict[str, str]:
    """Return one synthetic read-only ticket."""
    data = {"INC-42": {"status": "investigating", "owner": "payments-sre"}}
    return data.get(ticket_id, {"status": "not_found", "owner": "unassigned"})


root_agent = Agent(
    name="synthetic_support_agent",
    model=os.environ["GOOGLE_FDE_MODEL"],
    description="Reads synthetic incident status without side effects.",
    instruction="Use only the supplied read-only tool. State when a ticket is absent.",
    tools=[lookup_ticket],
)
