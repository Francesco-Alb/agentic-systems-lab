from collections.abc import Callable
from typing import Any

from pydantic import BaseModel


class Tool(BaseModel):
    """Represent an executable tool and its metadata."""

    name: str
    description: str
    function: Callable[..., Any]
    parameters: dict[str, Any]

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
