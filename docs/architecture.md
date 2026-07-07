# Architecture Notes

## Current Milestone: Smallest Working Agent Engine

JAYVIS now has a complete synchronous request path:

```text
HTTP Request
  -> Agent API Route
  -> AgentEngine
  -> LLMProvider
  -> FakeLLMProvider or OpenAIProvider
  -> AgentEngine
  -> HTTP Response
```

This is intentionally small. The system can receive a message, delegate it to a language model provider, and return a typed assistant response.

## Module Responsibilities

### API Layer

The API layer owns HTTP concerns:

- request validation
- dependency injection
- HTTP error responses
- route registration

It does not own agent behavior or provider-specific logic.

### Agent Engine

The Agent Engine owns the core agent use case:

- receive an `AgentRequest`
- translate it into an `LLMRequest`
- delegate generation to an `LLMProvider`
- return an `AgentResponse`

It does not know whether the provider is fake, OpenAI, OpenRouter, Groq, LM Studio, vLLM, or another OpenAI-compatible backend.

### LLM Provider Layer

The provider layer owns model communication:

- provider contract
- fake deterministic provider
- OpenAI-compatible provider
- provider-specific exception translation

SDK objects never leave the provider layer.

## Why There Is an LLMProvider Abstraction

The provider is an external boundary. Abstracting it early is justified because it gives immediate benefits:

- deterministic engine tests
- no network calls during unit testing
- no provider SDK leakage into the Agent Engine
- future provider swapping through configuration

This is different from adding an Event Bus, planner, executor, memory, or state machine. Those abstractions are still intentionally excluded until the code demonstrates a real need.

## Provider Compatibility

`OpenAIProvider` uses the official OpenAI Python SDK and the Chat Completions API surface. OpenAI's newer Responses API is the preferred OpenAI-native direction, but Chat Completions remains the most widely supported OpenAI-compatible API across third-party and local providers.

Configuration controls the provider:

- `JAYVIS_LLM_PROVIDER`
- `OPENAI_API_KEY`
- `OPENAI_BASE_URL`
- `OPENAI_MODEL`

## Error Handling

Provider configuration errors are returned as HTTP 500 responses because they are server setup problems.

Provider execution failures are returned as HTTP 502 responses because the API route is acting as a gateway to an upstream model provider.

Request validation failures are handled by FastAPI and returned as HTTP 422 responses.

## What Is Still Not Implemented

The following are intentionally absent:

- tool calling
- conversation memory
- planner
- executor
- Event Bus
- finite state machine
- RAG
- streaming
- async workflows
- retries
- telemetry
- plugin system

These will be added only when a milestone creates the design pressure for them.

## Next Architectural Pressure Point

Milestone 3 should introduce direct tool orchestration. That will create the first meaningful question about whether the Agent Engine is accumulating too many responsibilities or whether direct orchestration is still clear enough.
