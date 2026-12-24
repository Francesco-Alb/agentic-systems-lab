
# Agent Instructions

## Project overview

This repository is a practical learning lab for agentic systems, LLM applications, and AI orchestration.

Projects are developed incrementally, with an emphasis on understanding the underlying concepts rather than relying immediately on frameworks or abstractions.

## Development principles

- Prefer simple, readable, maintainable solutions over unnecessary abstraction.
- Introduce dependencies only when they serve a clear purpose.
- Explain unfamiliar concepts and non-obvious implementation decisions.
- Keep implementations as small as possible while demonstrating the intended concept.
- Avoid introducing functionality that is outside the scope of the current project.
- Do not silently change established project conventions.


## Python conventions

- Use Python type hints.
- Add informative docstrings to public modules, classes, functions, and methods (see "Docstring Guidelines").
- Follow the existing `src/` package structure.
- Use `uv` for dependency management.
- Use Pydantic when structured validation is useful, not automatically for every data structure.
- Use Ruff for formatting and linting.
- Write tests with pytest as functionality is developed.
- Keep tests independent of external APIs and paid model providers wherever possible.

### Docstring Guidelines

- **Format:** Use triple double-quotes (`"""..."""`) and Google-style docstrings.
- **Summary line:** Start with a concise, descriptive one-line summary ending in a period. Add a blank line before further details.
- **Focus on intent:** Explain what the code does, relevant edge cases, side effects, and units. Avoid repeating information already obvious from function names or type hints.
- **Sections:** Include `Args:`, `Returns:`, and `Raises:` only when they provide useful additional information. Omit types in docstrings when they are already specified in type annotations.
- **Private helpers:** Use brief one-line docstrings when helpful. Omit them for trivial private functions (e.g. `_helper`).


## Testing

- Add tests for core behaviour, edge cases, and expected failures.
- Prefer deterministic tests using mock objects or fake model responses.
- Do not make real API calls in ordinary unit tests.
- Run the relevant tests after modifying code.
- Do not weaken or remove tests merely to make an implementation pass.


## Git and documentation

- Use clear, conventional commit messages.
- Update relevant project documentation when functionality, usage, or project structure changes.
- Keep the root README focused on the repository, its roadmap, and general development instructions.
- Keep project-specific explanations in the corresponding project directory.
- Keep the repository structure shown in the root README up to date whenever directories or significant files are added, removed, or reorganised.


## Working with this repository

- Work on the current project unless explicitly asked to modify another one.
- Before adding a dependency, check whether an existing dependency or the Python standard library is sufficient.
- When a change affects the package structure, dependency configuration, or Docker environment, explain why.
- Do not invent API keys, credentials, or configuration values.