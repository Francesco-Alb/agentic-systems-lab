# 03 — Code Agents

## Overview

This mini-project explores code agents in [smolagents](https://github.com/huggingface/smolagents), focusing on how they differ from tool-calling agents and how generated Python code can be executed in different environments.

Unlike a `ToolCallingAgent`, which selects and invokes predefined tools, a `CodeAgent` generates Python code to solve a task. The code is then executed by a Python executor, and the resulting output is returned to the agent for further reasoning.

The project introduces two execution environments:

- **LocalPythonExecutor**: executes generated code through smolagents' restricted Python interpreter.
- **DockerExecutor**: executes generated code in a separate Docker container using a Jupyter kernel.

The main objective is to understand the relationship between the agent, the execution environment, and the generated code, rather than to build a production-ready execution sandbox.

## Architecture

```mermaid
flowchart TD
    A[User request] --> B[CodeAgent]
    B --> C[Language model]
    C --> D[Generate Python code]
    D --> E{Python executor}
    E -->|Local| F[LocalPythonExecutor]
    E -->|Docker| G[DockerExecutor]
    F --> H[Execute generated code]
    G --> I[Jupyter kernel in Docker container]
    I --> H
    H --> J[Execution result]
    J --> B
    B --> K[Final answer]
```

The `CodeAgent` manages the interaction with the language model and decides when to generate and execute code. The executor is responsible for running that code in the selected environment.

## Execution environments

### LocalPythonExecutor

The local executor runs generated code through a custom AST-based interpreter. It applies restrictions to the operations and imports available to the generated code.

The `additional_authorized_imports` parameter allows additional imports to be used by generated code. It does not install packages: any required packages must already be available in the local Python environment.

This executor is convenient for experimentation, but its restrictions should not be treated as a complete security boundary.

### DockerExecutor

The Docker executor runs generated code in a separate Docker container. It uses a Jupyter Kernel Gateway to create a Python kernel and communicate with it.

The executor manages the container lifecycle, including image creation, container startup, kernel initialisation, and cleanup.

The default image is based on Python 3.12 and installs the packages required to run the Jupyter kernel. Additional packages can be installed through the executor's `additional_imports` parameter.

**Import authorisation and package installation are different concerns:**

| Parameter | Purpose |
|---|---|
| `additional_authorized_imports` | Controls permitted imports for local code execution. |
| `additional_imports` | Specifies packages to install in the Docker execution environment. |

In the installed smolagents version used in this project, the `CodeAgent` forwards its `additional_authorized_imports` argument to remote executors as the package-installation argument. This is an implementation detail of the framework and should not be assumed to apply identically to every version.

Docker execution provides process and filesystem isolation through containers, but the default `DockerExecutor` configuration should not be considered a hardened sandbox. Resource limits, network access, Linux capabilities, and other security settings require additional consideration.

## Running the agent

The module provides a `create_code_agent()` factory that accepts an optional list of tools, a model identifier, an executor type, executor configuration, and additional authorised imports.

By default, the factory creates an agent using `LocalPythonExecutor`.

To run the example with the local executor:

```bash
uv run python -m agentic_systems_lab.smolagents.code_agent
```

To use Docker execution, select the Docker executor in the module's entry point:

```python
executor_type = "docker"
docker_kwargs = {"build_new_image": True}

agent = create_code_agent(
    executor_type=executor_type,
    executor_kwargs=docker_kwargs,
)
```

The Docker image is built when necessary, and the executor starts a container hosting the Jupyter kernel. After execution, the container is stopped and removed. The image is retained for subsequent runs unless manually removed.

The example uses a simple arithmetic task: calculating the sum and average of the integers from 1 to 1,000.

### Docker and development environments

Docker execution was tested successfully from the Windows host environment using the project's `uv` virtual environment.

Running the agent from inside the VS Code Dev Container introduced an additional networking complication. The development container could communicate with the Docker daemon through Docker-outside-of-Docker, but the executor's default connection to `127.0.0.1:8888` referred to the development container rather than the published Jupyter port on the host.

This is a networking issue associated with the particular nested container setup, not a requirement to run the agent outside containers in general. For this exercise, running the agent from the Windows environment while leaving generated-code execution to Docker was the simplest working configuration.

## Project files

| File | Description |
|---|---|
| [`code_agent.py`](../../../src/agentic_systems_lab/smolagents/code_agent.py) | Defines the `create_code_agent()` factory and an example using a `CodeAgent` with selectable execution environments. |
| [`first_agent.py`](../../../src/agentic_systems_lab/smolagents/first_agent.py) | Provides the shared model and agent creation utilities used by the code agent. |
| [`test_code_agent.py`](../../../tests/smolagents/test_code_agent.py) | Unit tests for the code-agent factory, including default settings and custom configuration. |

## Testing

The unit tests use `pytest` and mock the model and `CodeAgent` constructors. This allows the factory configuration to be tested without making external API calls or starting Docker containers.

Run the tests with:

```bash
pytest tests/smolagents/test_code_agent.py -v
```

Run the project's Ruff checks with:

```bash
ruff check .
ruff format --check .
```

## Key takeaways

This mini-project demonstrates that code agents differ from tool-calling agents primarily in how they interact with executable code. Rather than relying exclusively on predefined tools, a code agent can generate Python code dynamically and delegate its execution to a separate executor.

The choice of executor affects where and how the generated code runs. Local execution is simpler, while Docker execution provides a separate containerised environment. However, containerisation alone does not guarantee secure execution: a production system handling untrusted code would require a more carefully configured sandbox and additional security controls.

The broader lesson is that the agent's reasoning, the code it generates, and the environment in which that code executes are distinct components. Understanding their relationship is essential when designing reliable agentic systems.