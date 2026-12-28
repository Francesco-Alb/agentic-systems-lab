import pytest

from agentic_systems_lab.fundamentals.models import BaseModelClient
from tests.fundamentals.fakes import FakeModelClient


def test_base_model_client_cannot_be_instantiated():
    with pytest.raises(TypeError):
        BaseModelClient()


def test_fake_model_returns_predefined_response():
    expected = {"content": "The answer is 42."}
    model = FakeModelClient(responses=[expected])

    response = model.generate(messages=[], tools=[])

    assert response == expected
    assert model.call_count == 1


def test_fake_model_returns_responses_in_order():
    responses = [
        {"content": "First response"},
        {"content": "Second response"},
    ]
    model = FakeModelClient(responses=responses)

    first = model.generate(messages=[], tools=[])
    second = model.generate(messages=[], tools=[])

    assert first["content"] == "First response"
    assert second["content"] == "Second response"
    assert model.call_count == 2
