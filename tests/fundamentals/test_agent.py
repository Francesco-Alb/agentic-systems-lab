import pytest

from agentic_systems_lab.fundamentals.agent import Agent
from tests.fundamentals.fakes import FakeModelClient


def test_agent_returns_final_answer():
    model = FakeModelClient(
        responses=[
            {
                "content": "Hello!",
                "tool_call": None,
            }
        ]
    )

    agent = Agent(model=model)

    result = agent.run("Say hello.")

    assert result == "Hello!"
    assert model.call_count == 1


def test_agent_executes_tool_and_returns_final_answer():
    model = FakeModelClient(
        responses=[
            {
                "content": None,
                "tool_call": {
                    "name": "calculator",
                    "arguments": {
                        "a": 10,
                        "b": 5,
                        "operation": "add",
                    },
                },
            },
            {
                "content": "The result is 15.",
                "tool_call": None,
            },
        ]
    )

    agent = Agent(model=model)

    result = agent.run("What is 10 + 5?")

    assert result == "The result is 15."
    assert model.call_count == 2

    second_call_messages = model.calls[1]["messages"]

    assert second_call_messages[0] == {
        "role": "user",
        "content": "What is 10 + 5?",
    }
    assert second_call_messages[1]["tool_call"]["name"] == "calculator"
    assert second_call_messages[2] == {
        "role": "tool",
        "tool_name": "calculator",
        "content": "15.0",
    }


def test_agent_stops_after_max_iterations():
    model = FakeModelClient(
        responses=[
            {
                "content": None,
                "tool_call": {
                    "name": "calculator",
                    "arguments": {
                        "a": 10,
                        "b": 5,
                        "operation": "add",
                    },
                },
            },
            {
                "content": None,
                "tool_call": {
                    "name": "calculator",
                    "arguments": {
                        "a": 10,
                        "b": 5,
                        "operation": "add",
                    },
                },
            },
        ]
    )

    agent = Agent(model=model, max_iterations=2)

    with pytest.raises(RuntimeError, match="maximum"):
        agent.run("Calculate 10 + 5.")


def test_agent_completes_multiple_tool_calls():
    model = FakeModelClient(
        responses=[
            {
                "content": None,
                "tool_call": {
                    "name": "calculator",
                    "arguments": {
                        "a": 10,
                        "b": 5,
                        "operation": "multiply",
                    },
                },
            },
            {
                "content": None,
                "tool_call": {
                    "name": "calculator",
                    "arguments": {
                        "a": 50,
                        "b": 2,
                        "operation": "divide",
                    },
                },
            },
            {
                "content": "The final result is 25.",
                "tool_call": None,
            },
        ]
    )

    agent = Agent(model=model)

    result = agent.run("Multiply 10 by 5, then divide by 2.")

    assert result == "The final result is 25."
    assert model.call_count == 3
