from typing import Any

from .registry import TOOL_REGISTRY


def execute_tool(name: str, arguments: dict[str, Any]) -> Any:
    """Validate arguments and execute a registered tool."""

    if name not in TOOL_REGISTRY:
        raise ValueError(f"Unknown tool: {name}")

    tool = TOOL_REGISTRY[name]

    validated_arguments = tool.arguments_model.model_validate(arguments)

    return tool.function(**validated_arguments.model_dump())
