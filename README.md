# JAYVIS

JAYVIS, short for Jay Virtual Intelligent System, is a long-term open-source AI Operating System project.

The goal is not to build a thin chatbot wrapper. The goal is to grow a maintainable system centered on an Agent Engine that can eventually coordinate conversation, tools, memory, documents, coding workflows, browser automation, voice, vision, automation, and plugins.

This repository currently contains the first working backend vertical slice:

```text
Browser
  -> FastAPI
  -> Agent Route
  -> AgentEngine
  -> LLMProvider
  -> Fake or OpenAI-compatible provider
  -> HTTP Response
```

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

Milestone 2 intentionally excludes tool calling, memory, planning, execution, events, state machines, RAG, streaming, retries, telemetry, and plugins.

## Current Capabilities

- FastAPI backend with Swagger UI.
- Health endpoint.
- `POST /api/v1/agent/messages` endpoint.
- `AgentEngine` that delegates to an LLM provider.
- Deterministic `FakeLLMProvider` for tests and local development.
- `OpenAIProvider` built on the official OpenAI Python SDK.
- OpenAI-compatible configuration through environment variables.
- Structured JSON application logging.
- Unit tests with no network dependency.

## Project Structure

```text
backend/
  agent/
    engine/
      agent_engine.py    Agent orchestration
      models.py          Agent request and response models
  api/
    dependencies.py      FastAPI dependency construction
    errors.py            HTTP error mapping
    routes/
      agent.py           Agent HTTP endpoint
      health.py          Health endpoint
  config/
    logging.py           JSON logging setup
    settings.py          Environment-driven settings
  llm/
    providers/
      base.py            Provider protocol
      exceptions.py      Provider exception types
      fake.py            Deterministic provider
      models.py          Provider request and response models
      openai.py          OpenAI-compatible provider
  models/
    health.py
docs/
  architecture.md
tests/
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

Copy the example environment file:

```bash
cp .env.example .env
```

## Configuration

By default, JAYVIS uses the fake provider:

```env
JAYVIS_LLM_PROVIDER=fake
```

To use a real OpenAI-compatible provider:

```env
JAYVIS_LLM_PROVIDER=openai
OPENAI_API_KEY=your-api-key
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-5.4-mini
```

The same provider can later target compatible endpoints by changing only configuration:

```env
OPENAI_BASE_URL=https://openrouter.ai/api/v1
OPENAI_MODEL=provider/model-name
```

Do not commit `.env`. It is ignored by Git.

## Run Locally

Start the backend:

```bash
uvicorn backend.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Health check:

```bash
curl http://127.0.0.1:8000/api/v1/health
```

Send an agent message:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/agent/messages \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello JAYVIS"}'
```

With the fake provider, the response is deterministic:

```json
{
  "message": "JAYVIS received: Hello JAYVIS"
}
```

With the OpenAI provider configured, the response contains the model's generated text.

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

## Roadmap

1. Project foundation with FastAPI, configuration, testing, and tooling.
2. Smallest working Agent Engine with fake and OpenAI-compatible providers.
3. Direct tool orchestration with a minimal tool interface and registry.
4. Conversation memory.
5. Coupling review to decide whether an Event Bus is justified.
6. Planner, executor, and agent lifecycle state machine.
7. Document memory and retrieval.
8. Coding assistant workflows.
9. Browser, terminal, voice, vision, automation, and plugin ecosystem.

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
