# JAYVIS

JAYVIS, short for Jay Virtual Intelligent System, is a long-term open-source AI Operating System project.

The goal is not to build a thin chatbot wrapper. The goal is to grow a maintainable system centered on an Agent Engine that can eventually coordinate conversation, tools, memory, documents, coding workflows, browser automation, voice, vision, and plugins.

This repository is intentionally early. The current focus is a professional backend foundation that can support years of incremental engineering.

## Architecture Philosophy

JAYVIS is designed around a central Agent Engine, but the project avoids adding architectural patterns before they are justified by real code pressure.

Core principles:

- Keep modules small and focused.
- Prefer explicit code over clever abstractions.
- Use type hints for public functions and classes.
- Keep the API layer thin; application behavior belongs in domain modules.
- Prefer composition over inheritance.
- Avoid global mutable state.
- Add abstractions when they reduce demonstrated coupling or complexity.
- Test important behavior at the level where regressions are most likely.

The long-term architecture includes:

```text
backend/
  agent/
    engine/
    planner/
    executor/
    state_machine/
  events/
  tools/
    registry/
    builtin/
  llm/
    providers/
  memory/
    conversation/
    preferences/
    documents/
    projects/
  api/
  config/
  models/
  utils/
tests/
```

Not every directory exists yet. We add modules when a milestone needs them.

## Current Milestone

Milestone 1 establishes the backend foundation:

- FastAPI application factory
- health endpoint
- typed configuration with environment variable support
- Pydantic response models
- pytest test coverage for the first endpoint
- ruff and mypy configuration
- architecture notes

The Event Bus, tools, memory, planner, executor, and state machine are deliberately not implemented yet.

## Roadmap

1. Project foundation with FastAPI, configuration, testing, and tooling.
2. Smallest working Agent Engine with one LLM provider and no tools.
3. Direct tool orchestration with a minimal tool interface and registry.
4. Conversation memory.
5. Coupling review to decide whether an Event Bus is justified.
6. Planner, executor, and agent lifecycle state machine.
7. Document memory and retrieval.
8. Coding assistant workflows.
9. Browser, terminal, voice, vision, automation, and plugin ecosystem.

## Repository Structure

```text
backend/
  api/          HTTP routing
  config/       application configuration
  models/       shared typed models
  main.py       FastAPI app factory and ASGI app
docs/
  architecture.md
tests/
  test_health.py
```

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project with development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Copy the example environment file if you want local overrides:

```bash
cp .env.example .env
```

Run the API:

```bash
uvicorn backend.main:app --reload
```

Open the health endpoint:

```bash
curl http://127.0.0.1:8000/api/v1/health
```

## Quality Checks

Run tests:

```bash
pytest
```

Run linting:

```bash
ruff check .
```

Run type checking:

```bash
mypy backend tests
```

## Configuration

Configuration is loaded from environment variables with the `JAYVIS_` prefix.

Available settings:

- `JAYVIS_APP_NAME`
- `JAYVIS_ENVIRONMENT`
- `JAYVIS_API_PREFIX`

See `.env.example` for default local values.

## Contributing

JAYVIS is being built as a learning-focused, professional-grade open-source system.

Contribution expectations:

- Keep changes small and reviewable.
- Explain significant design decisions.
- Add or update tests for meaningful behavior.
- Avoid introducing broad abstractions without a demonstrated need.
- Keep secrets out of the repository.
- Run tests, linting, and type checking before opening a pull request.

## License

No license has been selected yet. Until a license is added, all rights are reserved by the project owner.
