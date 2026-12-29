import os

from dotenv import load_dotenv
from smolagents import OpenAIModel, ToolCallingAgent, tool


@tool
def calculate_square(number: float) -> float:
    """Calculate the square of a number.

    Args:
        number: The number to square.
    """
    return number**2


# TODO: introduce a provider argument (e.g., groq, google, ollama)
def create_model(model_id: str = "openai/gpt-oss-20b") -> OpenAIModel:
    """Create the language model."""

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY was not found.")

    return OpenAIModel(
        model_id=model_id,
        api_base="https://api.groq.com/openai/v1",
        api_key=api_key,
    )


def create_agent() -> ToolCallingAgent:
    """Create the tool-calling agent."""

    model = create_model()

    return ToolCallingAgent(
        tools=[calculate_square],
        model=model,
    )


if __name__ == "__main__":
    agent = create_agent()

    result = agent.run("What is the square of 17? Use the calculation tool.")

    print(result)
