from agentic_systems_lab.fundamentals.executor import execute_tool


def test_execute_registered_tools():
    calculator_result = execute_tool(
        "calculator",
        {"a": 10, "b": 5, "operation": "add"},
    )
    count_words_result = execute_tool(
        "count_words",
        {"text": "Agentic systems are interesting"},
    )

    assert calculator_result.success is True
    assert calculator_result.output == 15

    assert count_words_result.success is True
    assert count_words_result.output == 4


def test_execute_tool_with_different_arguments():
    result = execute_tool(
        "calculator",
        {"a": 10, "b": 2, "operation": "divide"},
    )

    assert result.success is True
    assert result.output == 5


def test_execute_unknown_tool():
    result = execute_tool("unknown_tool", {})

    assert result.success is False
    assert result.error == "Unknown tool: unknown_tool"


def test_execute_tool_rejects_invalid_argument_type():
    result = execute_tool(
        "calculator",
        {"a": "hello", "b": 5, "operation": "add"},
    )

    assert result.success is False
    assert result.error is not None


def test_execute_tool_rejects_invalid_literal():
    result = execute_tool(
        "calculator",
        {"a": 10, "b": 5, "operation": "power"},
    )

    assert result.success is False
    assert result.error is not None


def test_execute_tool_rejects_extra_arguments():
    result = execute_tool(
        "calculator",
        {"a": 10, "b": 5, "operation": "add", "extra": 1},
    )

    assert result.success is False
    assert result.error is not None


def test_execute_tool_rejects_missing_arguments():
    result = execute_tool(
        "calculator",
        {"a": 10, "b": 5},
    )

    assert result.success is False
    assert result.error is not None


def test_execute_tool_returns_error_when_tool_fails():
    result = execute_tool(
        "calculator",
        {"a": 10, "b": 0, "operation": "divide"},
    )

    assert result.success is False
    assert result.error == "Cannot divide by zero."
