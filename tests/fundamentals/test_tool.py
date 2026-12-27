import pytest
from pydantic import ValidationError

from agentic_systems_lab.fundamentals.tool import Tool
from agentic_systems_lab.fundamentals.tools import calculator, count_words

# Test plain TOOL


def test_tool_creation():
    tool = Tool.from_function(
        calculator,
        description="Perform arithmetic.",
    )

    assert tool.name == "calculator"
    assert tool.description == "Perform arithmetic."
    assert tool.function is calculator
    assert tool.arguments_model is not None


def test_tool_requires_name():
    with pytest.raises(ValidationError):
        Tool(
            description="Perform arithmetic.",
            function=calculator,
            parameters={"type": "object"},
        )


def test_tool_generates_openai_schema():
    tool = Tool.from_function(calculator)

    schema = tool.to_openai_schema()

    assert schema["type"] == "function"
    assert schema["function"]["name"] == "calculator"
    assert schema["function"]["parameters"] == tool.arguments_model.model_json_schema()


# Test pydantic schema generation


def test_schema_generated_from_calculator():
    tool = Tool.from_function(calculator)
    schema = tool.parameters

    assert schema["properties"]["a"]["type"] == "number"
    assert schema["properties"]["b"]["type"] == "number"
    assert schema["properties"]["operation"]["enum"] == [
        "add",
        "subtract",
        "multiply",
        "divide",
    ]


def test_schema_generated_from_count_words():
    tool = Tool.from_function(count_words)
    schema = tool.parameters

    assert schema["properties"]["text"]["type"] == "string"


def test_required_arguments_are_generated():
    tool = Tool.from_function(calculator)

    assert set(tool.parameters["required"]) == {"a", "b", "operation"}


def test_additional_arguments_are_forbidden():
    tool = Tool.from_function(calculator)

    assert tool.parameters["additionalProperties"] is False
