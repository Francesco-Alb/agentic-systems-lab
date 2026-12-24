
# Agentic Systems Lab 🤖

A practical learning repository exploring LLM-based agents, tool use, orchestration, and agentic applications.

The goal is to understand how agentic systems work by building small, progressively more capable projects. The emphasis is on implementation, experimentation, and evaluation rather than simply learning framework APIs.

## Learning objectives

- Understand the fundamentals of LLM-based agents and tool calling.
- Implement agent execution loops and structured tool interactions.
- Explore agent frameworks and orchestration patterns.
- Work with state, persistence, and human-in-the-loop workflows.
- Build practical agentic applications and research-oriented workflows.
- Develop good software engineering practices throughout the process.

## Project roadmap

| Project | Topic | Main focus |
|---|---|---|
| 01 | Agent fundamentals | Agent loops, tool calling, execution, and stopping conditions |
| 02 | First agent framework | Building agents with `smolagents` |
| 03 | Agent orchestration | Workflows, state, nodes, edges, and conditional routing with LangGraph |
| 04 | State and human-in-the-loop | Persistence, checkpoints, interruptions, and approvals |
| 05 | Research assistant | Multi-step research workflows, retrieval, and structured outputs |

Later extensions may explore local models with Ollama, MCP, RAG, and user-facing applications.

## Repository structure

```text
agentic-systems-lab/
├── .devcontainer/             # VS Code development container
├── projects/                  # Project documentation and experiments
├── src/
│   └── agentic_systems_lab/   # Installable Python package
├── tests/                     # Automated tests
├── .gitignore
├── .dockerignore
├── .env
├── .env.sample
├── .python-version
├── AGENTS.md                  # Instructions for AI coding agents
├── Dockerfile
├── LICENSE
├── pyproject.toml
├── README.md
└── uv.lock
```

## Technology stack

- **Python** – main programming language
- **uv** – dependency and environment management
- **pytest** – automated testing
- **Ruff** – linting and formatting
- **Git and GitHub** – version control
- **Docker and VS Code Dev Containers** – reproducible development environment
- **smolagents and LangGraph** – agent frameworks explored in later projects

Additional libraries and services will be introduced when needed.

## Getting started

The recommended development environment is the repository's VS Code Dev Container.

Synchronise the project environment:

```bash
uv sync --frozen
```

Run the test suite:

```bash
uv run pytest -v
```

Check code quality:

```bash
# Check for linting issues
uv run ruff check .

# Check formatting without modifying files
uv run ruff format --check .
```

Apply automatic fixes:

```bash
# Apply available linting fixes
uv run ruff check --fix .

# Format one file
uv run ruff format FILE.py

# Format all Python files
uv run ruff format .
```

## Development principles

Projects are developed incrementally. Each introduces a small set of concepts, implements them in code, and includes tests and documentation.

The repository prioritises:

- Understanding before abstraction.
- Small, testable implementations.
- Reproducible environments.
- Explicit configuration and secure handling of credentials.
- Documentation that explains both what was built and why.

## Windows, Docker and file permissions

When developing inside a Linux Dev Container on Windows, file permissions reported by Linux may differ from the permissions tracked by Git.

For example:

```bash
ls -l file.py
```

may show executable permissions (`-rwxrwxrwx`), even though Git tracks the file as non-executable (`100644`).

Check the permissions Git actually tracks with:

```bash
git ls-files --stage
```

This distinction matters because Ruff's `EXE002` rule may report false positives when Windows files are mounted into a Linux container. We ignore this rule in the Ruff configuration rather than modifying file permissions or adding unnecessary shebangs.

**Python package structure:** use `__init__.py` to mark regular packages and subpackages. These files can be empty. Test directories do not necessarily need them; pytest can discover tests without treating those directories as Python packages.
