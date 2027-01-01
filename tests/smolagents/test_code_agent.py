import agentic_systems_lab.smolagents.code_agent as code_agent_module
from agentic_systems_lab.smolagents.code_agent import create_code_agent


def test_create_code_agent_uses_default_configuration(monkeypatch):
    captured = {}
    expected_model = object()
    expected_agent = object()

    def fake_create_model(*, model_id):
        captured["model_id"] = model_id
        return expected_model

    def fake_code_agent(**kwargs):
        captured["agent_kwargs"] = kwargs
        return expected_agent

    monkeypatch.setattr(code_agent_module, "create_model", fake_create_model)
    monkeypatch.setattr(code_agent_module, "CodeAgent", fake_code_agent)

    agent = create_code_agent()

    assert agent is expected_agent
    assert captured["model_id"] == "qwen/qwen3.8-27b"

    kwargs = captured["agent_kwargs"]
    assert kwargs["tools"] == []
    assert kwargs["model"] is expected_model
    assert kwargs["executor_type"] == "local"
    assert kwargs["executor_kwargs"] is None
    assert kwargs["additional_authorized_imports"] is None


def test_create_code_agent_forwards_custom_configuration(monkeypatch):
    captured = {}
    expected_model = object()
    expected_agent = object()
    tools = [object()]
    executor_kwargs = {"build_new_image": False}
    authorized_imports = ["numpy"]

    def fake_create_model(*, model_id):
        captured["model_id"] = model_id
        return expected_model

    def fake_code_agent(**kwargs):
        captured["agent_kwargs"] = kwargs
        return expected_agent

    monkeypatch.setattr(code_agent_module, "create_model", fake_create_model)
    monkeypatch.setattr(code_agent_module, "CodeAgent", fake_code_agent)

    agent = create_code_agent(
        tools=tools,
        model_id="custom-model",
        executor_type="docker",
        executor_kwargs=executor_kwargs,
        additional_authorized_imports=authorized_imports,
    )

    assert agent is expected_agent
    assert captured["model_id"] == "custom-model"

    kwargs = captured["agent_kwargs"]
    assert kwargs["tools"] is tools
    assert kwargs["model"] is expected_model
    assert kwargs["executor_type"] == "docker"
    assert kwargs["executor_kwargs"] is executor_kwargs
    assert kwargs["additional_authorized_imports"] == authorized_imports
