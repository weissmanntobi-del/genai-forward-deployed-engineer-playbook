from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Literal

from .guardrails import approve_tool_call
from .models import ToolExecution, ToolSpec


@dataclass(frozen=True)
class ToolContext:
    user_groups: frozenset[str]
    approved_call_ids: frozenset[str] = frozenset()


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    handler: Callable[..., Any]
    input_schema: dict[str, Any]
    risk: Literal["read", "draft", "write"] = "read"
    requires_approval: bool = False

    def spec(self) -> ToolSpec:
        return ToolSpec(
            name=self.name,
            description=self.description,
            input_schema=self.input_schema,
            risk=self.risk,
            requires_approval=self.requires_approval,
        )


class ToolRegistry:
    def __init__(self, tools: list[Tool]):
        if len({tool.name for tool in tools}) != len(tools):
            raise ValueError("tool names must be unique")
        self.tools = {tool.name: tool for tool in tools}

    @property
    def allowlist(self) -> frozenset[str]:
        return frozenset(self.tools)

    @property
    def specs(self) -> tuple[ToolSpec, ...]:
        return tuple(tool.spec() for tool in self.tools.values())

    def execute(
        self,
        call_id: str,
        name: str,
        arguments: dict[str, object],
        context: ToolContext,
    ) -> ToolExecution:
        decision = approve_tool_call(name, arguments, self.allowlist)
        if not decision.allowed:
            return ToolExecution(call_id, name, "denied", error=",".join(decision.reasons))

        tool = self.tools[name]
        if tool.requires_approval and call_id not in context.approved_call_ids:
            return ToolExecution(call_id, name, "denied", error="human_approval_required")

        try:
            output = tool.handler(**arguments)
        except TimeoutError as exc:
            return ToolExecution(call_id, name, "unknown", error=str(exc) or "tool_timeout")
        except (TypeError, ValueError, KeyError) as exc:
            return ToolExecution(call_id, name, "failed", error=f"invalid_tool_call:{exc}")
        except Exception as exc:  # defensive boundary around external tools
            return ToolExecution(call_id, name, "failed", error=f"tool_error:{type(exc).__name__}")
        return ToolExecution(call_id, name, "completed", output=output)


def lookup_ticket(ticket_id: str) -> dict[str, str]:
    tickets = {
        "INC-42": {"status": "investigating", "severity": "high", "owner": "payments-sre"},
        "INC-7": {"status": "resolved", "severity": "medium", "owner": "identity-sre"},
    }
    return tickets.get(
        ticket_id, {"status": "not_found", "severity": "unknown", "owner": "unassigned"}
    )


def get_service_health(service: str) -> dict[str, object]:
    health = {
        "payments": {"healthy": False, "error_rate": 0.17, "as_of": "synthetic"},
        "identity": {"healthy": True, "error_rate": 0.001, "as_of": "synthetic"},
    }
    return health.get(service, {"healthy": None, "error_rate": None, "as_of": "synthetic"})


def create_rollback_draft(service: str, target_version: str) -> dict[str, str]:
    return {
        "status": "draft_created",
        "service": service,
        "target_version": target_version,
    }


def default_registry() -> ToolRegistry:
    return ToolRegistry(
        [
            Tool(
                "lookup_ticket",
                "Read one synthetic incident ticket by exact ticket ID.",
                lookup_ticket,
                {
                    "type": "object",
                    "properties": {"ticket_id": {"type": "string"}},
                    "required": ["ticket_id"],
                    "additionalProperties": False,
                },
            ),
            Tool(
                "get_service_health",
                "Read synthetic service health for an allow-listed service name.",
                get_service_health,
                {
                    "type": "object",
                    "properties": {"service": {"type": "string"}},
                    "required": ["service"],
                    "additionalProperties": False,
                },
            ),
            Tool(
                "create_rollback_draft",
                "Create a reversible synthetic rollback draft; never executes a rollback.",
                create_rollback_draft,
                {
                    "type": "object",
                    "properties": {
                        "service": {"type": "string"},
                        "target_version": {"type": "string"},
                    },
                    "required": ["service", "target_version"],
                    "additionalProperties": False,
                },
                risk="draft",
                requires_approval=True,
            ),
        ]
    )
