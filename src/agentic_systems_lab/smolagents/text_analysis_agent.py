from agentic_systems_lab.smolagents.custom_tools import (
    count_words,
    extract_keywords,
    get_text_statistics,
)
from agentic_systems_lab.smolagents.first_agent import create_agent

if __name__ == "__main__":
    agent = create_agent(
        tools=[
            count_words,
            get_text_statistics,
            extract_keywords,
        ],
        model_id="qwen/qwen3.8-27b",
    )

    result = agent.run(
        "Analyse this text: "
        "'Natural language processing allows researchers to analyse "
        "political discourse and identify important themes.' "
        "Give me its statistics and extract keywords."
    )

    print(result)
