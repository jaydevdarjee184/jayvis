# Architecture Notes

## Current Milestone: Backend Foundation

The current backend intentionally contains only infrastructure needed to start the project safely:

- `backend.main` creates the FastAPI application.
- `backend.api` owns HTTP routing.
- `backend.config` owns runtime configuration.
- `backend.models` owns typed request and response models.

The Agent Engine, tools, memory, planner, executor, state machine, and event bus are not implemented yet.

## Why No Event Bus Yet?

JAYVIS is expected to become event-driven over time, but the first implementation should not introduce that abstraction before the code demonstrates a real coupling problem.

For now, direct calls are easier to read, debug, and test. We will reconsider an event bus when multiple modules need to react to the same lifecycle action, or when direct dependencies make the Agent Engine difficult to change safely.

## Near-Term Extension Point

The next milestone should add the smallest useful Agent Engine behind the API layer:

1. Define an LLM provider interface.
2. Add one concrete provider.
3. Add an Agent Engine that accepts a user message and returns a model response.
4. Add one API route that delegates to the engine.

The API layer should stay thin. Agent behavior belongs in `backend.agent`, not in route handlers.
