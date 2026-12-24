from agentic_systems_lab.fundamentals.schemas import CALCULATOR_SCHEMA


def test_calculator_schema_has_correct_name():
    assert CALCULATOR_SCHEMA["function"]["name"] == "calculator"


def test_calculator_schema_defines_required_arguments():
    parameters = CALCULATOR_SCHEMA["function"]["parameters"]

    assert set(parameters["required"]) == {"a", "b", "operation"}


def test_calculator_schema_defines_valid_operations():
    operation = CALCULATOR_SCHEMA["function"]["parameters"]["properties"]["operation"]

    assert operation["enum"] == ["add", "subtract", "multiply", "divide"]


def test_calculator_schema_rejects_additional_arguments():
    parameters = CALCULATOR_SCHEMA["function"]["parameters"]

    assert parameters["additionalProperties"] is False
