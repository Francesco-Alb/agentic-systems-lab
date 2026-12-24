import pytest

from agentic_systems_lab.fundamentals.registry import TOOL_REGISTRY


def test_tool_is_registered():
    assert "calculator" in TOOL_REGISTRY
    assert "count_words" in TOOL_REGISTRY


def test_registered_tool_is_callable():
    assert callable(TOOL_REGISTRY["calculator"])
    assert callable(TOOL_REGISTRY["count_words"])


def test_registered_tool_can_be_executed():
    assert TOOL_REGISTRY["calculator"](10, 5, "add") == 15
    assert TOOL_REGISTRY["count_words"]("Agentic systems are interesting") == 4


def test_duplicate_registration():
    from agentic_systems_lab.fundamentals.registry import register_tool

    with pytest.raises(ValueError, match="already registered"):
        register_tool("calculator", lambda: None)
