from collections.abc import Callable

from .tools import calculator, count_words

TOOL_REGISTRY: dict[str, Callable] = {}


def register_tool(name: str, function: Callable) -> None:
    """Register a Python function under a given tool name."""

    if name in TOOL_REGISTRY:
        raise ValueError(f"Tool already registered: {name}")

    TOOL_REGISTRY[name] = function


register_tool("calculator", calculator)
register_tool("count_words", count_words)
