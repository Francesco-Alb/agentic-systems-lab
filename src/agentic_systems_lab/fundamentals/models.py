from abc import ABC, abstractmethod
from typing import Any


class BaseModelClient(ABC):
    """Define the interface for a language model client."""

    @abstractmethod
    def generate(
        self,
        messages: list[dict[str, str]],
        tools: list[dict[str, Any]],
    ) -> dict[str, Any]:
        """Generate a response, optionally requesting a tool call."""
        ...
