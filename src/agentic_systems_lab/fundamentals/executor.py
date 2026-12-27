from .registry import TOOL_REGISTRY


def execute_tool(name: str, arguments: dict) -> object:
    """Look up and execute a registered tool."""

    if name not in TOOL_REGISTRY:
        raise ValueError(f"Unknown tool: {name}")

    tool = TOOL_REGISTRY[name]

    return tool.function(**arguments)
