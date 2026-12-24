from agentic_systems_lab.fundamentals.registry import TOOL_REGISTRY


def test_calculator_is_registered():
    assert "calculator" in TOOL_REGISTRY


def test_registered_tool_is_callable():
    tool = TOOL_REGISTRY["calculator"]

    assert callable(tool)


def test_registered_tool_can_be_executed():
    tool = TOOL_REGISTRY["calculator"]

    assert tool(10, 5, "add") == 15
