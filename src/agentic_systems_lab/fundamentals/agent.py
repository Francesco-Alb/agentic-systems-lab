from typing import Any

from .executor import execute_tool
from .models import BaseModelClient
from .registry import TOOL_REGISTRY


class Agent:
    """Coordinate model interactions and tool execution."""

    def __init__(
        self,
        model: BaseModelClient,
        max_iterations: int = 5,
    ) -> None:
        self.model = model
        self.max_iterations = max_iterations

    def run(self, user_message: str) -> str:
        """Run the agent until it produces a final answer or reaches its limit."""

        messages: list[dict[str, Any]] = [{"role": "user", "content": user_message}]

        tools = [tool.to_openai_schema() for tool in TOOL_REGISTRY.values()]

        for _ in range(self.max_iterations):
            response = self.model.generate(
                messages=messages,
                tools=tools,
            )

            tool_call = response.get("tool_call")

            if tool_call is None:
                return response["content"]

            result = execute_tool(
                name=tool_call["name"],
                arguments=tool_call["arguments"],
            )

            messages.append(
                {
                    "role": "assistant",
                    "tool_call": tool_call,
                }
            )

            messages.append(
                {
                    "role": "tool",
                    "tool_name": result.tool_name,
                    "content": (
                        str(result.output)
                        if result.success
                        else f"Error: {result.error}"
                    ),
                }
            )

        raise RuntimeError(
            f"Agent reached its maximum of {self.max_iterations} iterations."
        )
