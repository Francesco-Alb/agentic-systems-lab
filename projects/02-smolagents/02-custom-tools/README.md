# Mini-project 02 — Custom Tools

## Objective

Explore how to define, expose, and compose custom Python tools using `smolagents`.

## Implementation

Three text-analysis tools were implemented:

- `count_words`: counts words in a text.
- `get_text_statistics`: calculates character, word, and sentence counts.
- `extract_keywords`: extracts unique words subject to a minimum length.

The tools are exposed using the `@tool` decorator and integrated into a `ToolCallingAgent`.

## Architecture

```mermaid
flowchart TD
    A[User request] --> B[ToolCallingAgent]
    B --> C[Language model]
    C --> D{Select tools}
    D --> E[count_words]
    D --> F[get_text_statistics]
    D --> G[extract_keywords]
    E --> H[Tool results]
    F --> H
    G --> H
    H --> B
    B --> I[Final response]
```

## Key takeaways

The `@tool` decorator converts ordinary Python functions into tools that `smolagents` can expose to a language model.

Tool metadata is generated from function signatures, type annotations, and docstrings. The framework handles much of the schema generation, registration, and execution infrastructure.

However, developers remain responsible for the underlying implementation, input/output design, documentation, and testing.

The exercise also demonstrated that tool-calling reliability varies across language models. A model may execute individual tool calls successfully but fail when generating subsequent responses or structured tool arguments.

## Project files

| File | Description |
|---|---|
| [`custom_tools.py`](../../../src/agentic_systems_lab/smolagents/custom_tools.py) | Defines the text-analysis tools: `count_words`, `get_text_statistics`, and `extract_keywords`. |
| [`text_analysis_agent.py`](../../../src/agentic_systems_lab/smolagents/text_analysis_agent.py) | Creates an agent equipped with the custom text-analysis tools. |
| [`test_custom_tools.py`](../../../tests/smolagents/test_custom_tools.py) | Unit tests for the individual text-analysis tools. |

**Configuration:**
- `.env` — Stores the Groq API key (`GROQ_API_KEY`). This file is excluded from version control.
- `.env.sample` — Provides a template for the required environment variables.

## Testing

Unit tests cover the underlying Python functions independently of external model providers:

```bash
pytest tests/smolagents/ -v
ruff check .
ruff format --check .
```