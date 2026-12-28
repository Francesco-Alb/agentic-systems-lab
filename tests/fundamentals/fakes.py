from typing import Any

from agentic_systems_lab.fundamentals.models import BaseModelClient


class FakeModelClient(BaseModelClient):
    """Return predefined responses instead of calling an actual model."""

    def __init__(self, responses: list[dict[str, Any]]) -> None:
        self.responses = responses
        self.call_count = 0
        self.calls: list[dict[str, Any]] = []

    def generate(
        self,
        messages: list[dict[str, str]],
        tools: list[dict[str, Any]],
    ) -> dict[str, Any]:
        """Generate a response, optionally requesting a tool call."""
        response = self.responses[self.call_count]
        self.call_count += 1
        self.calls.append(
            {
                "messages": messages.copy(),
                "tools": tools.copy(),
            }
        )

        return response
