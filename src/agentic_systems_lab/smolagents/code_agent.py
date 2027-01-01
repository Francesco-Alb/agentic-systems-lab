from typing import Any, Literal

from smolagents import CodeAgent, Tool

from agentic_systems_lab.smolagents.first_agent import create_model


def create_code_agent(
    tools: list[Tool] | None = None,
    model_id: str = "qwen/qwen3.8-27b",
    executor_type: Literal["local", "docker"] = "local",
    executor_kwargs: dict[str, Any] | None = None,
    additional_authorized_imports: list[str] | None = None,
) -> CodeAgent:
    """Create a code agent with the selected execution environment."""

    return CodeAgent(
        tools=tools or [],
        model=create_model(model_id=model_id),
        executor_type=executor_type,
        executor_kwargs=executor_kwargs,
        additional_authorized_imports=additional_authorized_imports,
    )


if __name__ == "__main__":
    executor_type = "docker"
    docker_kwargs = {
        "build_new_image": False
    }  # set to True if image was already created

    agent = create_code_agent(
        executor_type=executor_type,
        executor_kwargs=docker_kwargs if executor_type == "docker" else {},
        additional_imports=["numpy"],  # not really necessary for this exercise
    )

    try:
        result = agent.run(
            "Calculate the sum of all integers from 1 to 1000. "
            "Then calculate their average. Explain the results."
        )
        print(result)
    finally:
        if executor_type == "docker":
            agent.python_executor.cleanup()


# """ AGENT ANSWER:
# Final answer:
# Sum of integers from 1 to 1000 = 500,500
# Average = 500,500 / 1,000 = 500.5

# Explanation:
# - The sum of the first n positive integers is given by the triangular number formula S =
# n(n+1)/2.
# For n = 1000: S = 1000 * 1001 / 2 = 500,500.
# - The average (arithmetic mean) of a set of numbers is their sum divided by the count.
# Here, average = 500,500 / 1,000 = 500.5.
# - Note that for a consecutive arithmetic sequence like 1, 2, ..., 1000, the average is
# always equal to the midpoint of the first and last terms: (1 + 1000) / 2 = 500.5, which
# matches our result.
# - The result is not an integer (500.5) because there is an even number of terms (1000), so
# the median falls between two consecutive integers (500 and 501).
# """
