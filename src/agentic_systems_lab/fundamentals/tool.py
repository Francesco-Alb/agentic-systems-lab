import inspect
from collections.abc import Callable
from typing import Any, get_type_hints

from pydantic import BaseModel, ConfigDict, create_model


def generate_parameters_schema(function: Callable[..., Any]) -> dict[str, Any]:
    """Generate a JSON Schema for a function's parameters."""

    signature = inspect.signature(function)
    type_hints = get_type_hints(function)

    fields = {}

    for name, parameter in signature.parameters.items():
        if parameter.kind not in (
            inspect.Parameter.POSITIONAL_OR_KEYWORD,
            inspect.Parameter.KEYWORD_ONLY,
        ):
            raise TypeError(f"Unsupported parameter type: {name}")

        if name not in type_hints:
            raise TypeError(f"Missing type annotation: {name}")

        default = (
            ... if parameter.default is inspect.Parameter.empty else parameter.default
        )

        fields[name] = (type_hints[name], default)

    return create_model(
        f"{function.__name__.title()}Arguments",
        __config__=ConfigDict(extra="forbid"),
        **fields,
    )


class Tool(BaseModel):
    """Represent an executable tool and its metadata."""

    name: str
    description: str
    function: Callable[..., Any]
    parameters: dict[str, Any]
    arguments_model: type[BaseModel]

    @classmethod
    def from_function(
        cls,
        function: Callable[..., Any],
        name: str | None = None,
        description: str | None = None,
    ) -> "Tool":
        """Create a Tool automatically from a Python function."""

        arguments_model = generate_parameters_schema(function)

        return cls(
            name=name or function.__name__,
            description=description or inspect.getdoc(function) or "",
            function=function,
            arguments_model=arguments_model,
            parameters=arguments_model.model_json_schema(),
        )

    def to_openai_schema(self) -> dict[str, Any]:
        """Return the tool definition in OpenAI-compatible format."""

        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            },
        }


class ToolExecutionResult(BaseModel):
    """Represent the outcome of a tool execution."""

    tool_name: str
    success: bool
    output: Any = None
    error: str | None = None
