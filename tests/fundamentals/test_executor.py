import pytest

from agentic_systems_lab.fundamentals.executor import execute_tool


def test_execute_registered_tools():
    assert (
        execute_tool(
            "calculator",
            {"a": 10, "b": 5, "operation": "add"},
        )
        == 15
    )

    assert (
        execute_tool(
            "count_words",
            {"text": "Agentic systems are interesting"},
        )
        == 4
    )


def test_execute_tool_with_different_arguments():
    result = execute_tool(
        "calculator",
        {"a": 10, "b": 2, "operation": "divide"},
    )

    assert result == 5


def test_execute_unknown_tool():
    with pytest.raises(ValueError, match="Unknown tool"):
        execute_tool("unknown_tool", {})


def test_execute_tool_with_missing_arguments():
    with pytest.raises(TypeError):
        execute_tool("calculator", {"a": 10})


def test_execute_tool_with_unexpected_arguments():
    with pytest.raises(TypeError):
        execute_tool(
            "calculator",
            {"a": 10, "b": 5, "operation": "add", "extra": 1},
        )
