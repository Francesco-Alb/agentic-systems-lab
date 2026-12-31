from smolagents import CodeAgent

from agentic_systems_lab.smolagents.first_agent import create_model


def create_code_agent(model_id: str = "qwen/qwen3.8-27b") -> CodeAgent:
    """Create a code agent using the configured language model."""
    return CodeAgent(tools=[], model=create_model(model_id=model_id))


if __name__ == "__main__":
    agent = create_code_agent()

    result = agent.run(
        "Calculate the sum of all integers from 1 to 1000. "
        "Then calculate their average. Explain the results."
    )

    print(result)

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
