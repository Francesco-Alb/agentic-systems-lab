# Mini-project 01 — First Agent

## Objective

Build a basic tool-calling agent using [smolagents](https://github.com/huggingface/smolagents) and Groq as the model provider.

The exercise introduces the core abstractions of `smolagents`: models, tools, agents, and the execution loop.

## Implementation

The agent uses:

- **Model:** `openai/gpt-oss-20b`, accessed through Groq's OpenAI-compatible API.
- **Agent:** `ToolCallingAgent`, which manages tool calls and execution.
- **Tool:** `calculate_square`, a simple Python function decorated with `@tool`.

Model construction and agent construction are separated into `create_model()` and `create_agent()`.

## Architecture

```mermaid
flowchart TD
    A[User request] --> B[ToolCallingAgent]
    B --> C[Language model]
    C --> D{Tool call required?}
    D -->|Yes| E[Tool execution]
    E --> F[calculate_square]
    F --> G[Tool result]
    G --> B
    D -->|No| H[Final response]
```

The model determines whether a tool is needed and generates the tool call. The framework handles the execution, passes the result back to the model, and manages the interaction until a final response is produced.

## Running the agent

From the repository root:

```bash
uv run python -m agentic_systems_lab.smolagents.first_agent
```

The application requires a Groq API key in the root `.env` file:

```dotenv
GROQ_API_KEY=your_api_key
```

## Testing

The tool is tested independently of the model provider:

```bash
uv run pytest tests/smolagents/ -v
uv run ruff check .
uv run ruff format --check .
```

The model interaction is an integration test and is executed manually to avoid external API calls in the regular test suite.

## Key takeaways

Compared with the manually implemented agent in Project 01, `smolagents` provides several abstractions out of the box:

- Tool registration and metadata generation through `@tool`.
- Tool argument schemas and validation.
- Tool execution and result handling.
- The agent loop and interaction with the language model.

These mechanisms still exist internally. The framework simply removes the need to implement them ourselves.

The developer remains responsible for defining useful tools, selecting and configuring models, setting agent behaviour, and handling reliability and security.