from .tool import Tool
from .tools import calculator, count_words

TOOL_REGISTRY: dict[str, Tool] = {}


def register_tool(tool: Tool) -> None:
    """Register a Tool object."""

    if tool.name in TOOL_REGISTRY:
        raise ValueError(f"Tool already registered: {tool.name}")

    TOOL_REGISTRY[tool.name] = tool


register_tool(Tool.from_function(calculator))
register_tool(Tool.from_function(count_words))
