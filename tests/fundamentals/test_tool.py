import pytest
from pydantic import ValidationError

from agentic_systems_lab.fundamentals.tool import Tool
from agentic_systems_lab.fundamentals.tools import calculator


def test_tool_creation():
    tool = Tool(
        name="calculator",
        description="Perform arithmetic.",
        function=calculator,
        parameters={"type": "object"},
    )

    assert tool.name == "calculator"
    assert tool.function is calculator


def test_tool_requires_name():
    with pytest.raises(ValidationError):
        Tool(
            description="Perform arithmetic.",
            function=calculator,
            parameters={"type": "object"},
        )


def test_tool_enerates_openai_schema():
    tool = Tool(
        name="calculator",
        description="Perform arithmetic.",
        function=calculator,
        parameters={
            "type": "object",
            "properties": {"a": {"type": "number"}},
            "required": ["a"],
        },
    )

    schema = tool.to_openai_schema()

    assert schema["type"] == "function"
    assert schema["function"]["name"] == "calculator"
    assert schema["function"]["parameters"]["required"] == ["a"]
