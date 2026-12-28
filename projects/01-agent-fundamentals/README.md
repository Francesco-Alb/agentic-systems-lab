# 01 — Agent Fundamentals

## Overview

This project introduces the fundamental mechanics of tool-using AI agents through a minimal implementation built from scratch, without relying on an agent framework.

The objective is to understand how an agent coordinates a language model with external tools, how tool calls are represented and executed, and how the interaction between the model and the execution environment forms an iterative process.

Rather than connecting a language model immediately, the implementation starts with a mock model that returns predefined responses. This makes it possible to develop and test the underlying architecture independently of external APIs.

## Learning objectives

The project covers:

- **Tool definition and registration:** representing Python functions as tools and making them available to an agent.
- **Schema generation:** automatically generating JSON-compatible argument schemas from Python function signatures and type annotations.
- **Argument validation:** validating incoming tool arguments with Pydantic before execution.
- **Tool execution:** resolving tool calls through a registry and executing the corresponding functions.
- **Execution results:** standardising successful executions and errors through a structured result model.
- **Model abstraction:** defining a common interface for language model clients.
- **Agent execution loop:** coordinating model interactions, tool execution, conversation history and stopping conditions.
- **Testing:** using a fake model to simulate tool calls and test agent behaviour without external API dependencies.

## Architecture

The implementation follows a simple interaction cycle:

```mermaid
flowchart TD
    A[User request] --> B[Agent]
    B --> C[Model client]
    C --> D{Model response}
    D -->|Final answer| E[Return response]
    D -->|Tool request| F[Executor]
    F --> G[Tool registry]
    G --> H[Argument validation]
    H --> I[Execute tool]
    I --> J[Tool execution result]
    J --> B
```

The model determines whether a tool is needed and specifies the requested operation. The agent coordinates the interaction, while the executor validates and executes the tool call. The resulting output is added to the conversation history and sent back to the model.

The loop continues until the model produces a final answer or the maximum number of iterations is reached.

## Implementation

The implementation is located in [`src/agentic_systems_lab/fundamentals/`](../../src/agentic_systems_lab/fundamentals/).

| Module | Responsibility |
|---|---|
| [`tools.py`](../../src/agentic_systems_lab/fundamentals/tools.py) | Defines the example tools (`calculator` and `count_words`). |
| [`tool.py`](../../src/agentic_systems_lab/fundamentals/tool.py) | Defines the `Tool` abstraction, generates argument schemas and represents execution results. |
| [`registry.py`](../../src/agentic_systems_lab/fundamentals/registry.py) | Registers and stores available tools. |
| [`executor.py`](../../src/agentic_systems_lab/fundamentals/executor.py) | Validates arguments and executes registered tools. |
| [`models.py`](../../src/agentic_systems_lab/fundamentals/models.py) | Defines the abstract interface for language model clients. |
| [`agent.py`](../../src/agentic_systems_lab/fundamentals/agent.py) | Implements the agent execution loop. |

The tests are located in [`tests/fundamentals/`](../../tests/fundamentals/). They cover individual components as well as complete agent interactions, including multiple consecutive tool calls, invalid arguments, execution errors and iteration limits.

## Development approach

The project was developed incrementally, starting with simple Python functions and a basic registry before introducing more structured abstractions.

The main development milestones were:

1. Implementing basic tools and a tool registry.
2. Introducing tool abstractions and automatic JSON schema generation.
3. Adding argument validation and structured execution results.
4. Defining a model interface and implementing a fake model client.
5. Building the agent execution loop and testing complete tool-use interactions.

This progression makes it possible to distinguish the underlying mechanics of an agent from the abstractions later provided by dedicated frameworks.

## Running the tests

From the repository root:

```bash
uv run pytest tests/fundamentals/ -v
```

Run the project's code-quality checks with:

```bash
uv run ruff check .
uv run ruff format --check .
```

## Scope and limitations

This is a deliberately minimal implementation intended for learning purposes.

The model client is currently represented by a fake implementation that returns predefined responses. Consequently, the agent does not yet perform actual language-model inference or independently decide which tools to call.

The response format and conversation protocol are also simplified. A production implementation would need to account for provider-specific message formats, API errors, timeouts, tool-call identifiers, retries and other execution concerns.

These aspects will be explored in subsequent projects using established agent frameworks.

## Key takeaway

A tool-using agent is an iterative system that connects model-generated decisions with executable operations. Frameworks abstract much of the implementation, but the underlying process remains the same: receive a model response, interpret its intent, execute the requested operation when necessary, and feed the result back into the conversation.