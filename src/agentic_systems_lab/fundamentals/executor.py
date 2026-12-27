from typing import Any

from .registry import TOOL_REGISTRY
from .tool import ToolExecutionResult


def execute_tool(
    name: str,
    arguments: dict[str, Any],
) -> ToolExecutionResult:
    """Validate arguments, execute a registered tool, and return the result."""

    if name not in TOOL_REGISTRY:
        return ToolExecutionResult(
            tool_name=name,
            success=False,
            error=f"Unknown tool: {name}",
        )

    tool = TOOL_REGISTRY[name]

    try:
        validated_arguments = tool.arguments_model.model_validate(arguments)
        output = tool.function(**validated_arguments.model_dump())

        return ToolExecutionResult(
            tool_name=name,
            success=True,
            output=output,
        )

    except Exception as exc:
        return ToolExecutionResult(
            tool_name=name,
            success=False,
            error=str(exc),
        )
