from .tool import Tool
from .tools import calculator, count_words

TOOL_REGISTRY: dict[str, Tool] = {}


def register_tool(tool: Tool) -> None:
    """Register a Tool object."""

    if tool.name in TOOL_REGISTRY:
        raise ValueError(f"Tool already registered: {tool.name}")

    TOOL_REGISTRY[tool.name] = tool


register_tool(
    Tool(
        name="calculator",
        description="Perform a basic arithmetic operation on two numbers.",
        function=calculator,
        parameters={
            "type": "object",
            "properties": {
                "a": {"type": "number"},
                "b": {"type": "number"},
                "operation": {
                    "type": "string",
                    "enum": ["add", "subtract", "multiply", "divide"],
                    "description": "The arithmetic operation to perform.",
                },
            },
            "required": ["a", "b", "operation"],
            "additionalProperties": False,
        },
    )
)

register_tool(
    Tool(
        name="count_words",
        description="Count the number of words in a text passage.",
        function=count_words,
        parameters={
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "The text passage to analyse.",
                }
            },
            "required": ["text"],
            "additionalProperties": False,
        },
    )
)
