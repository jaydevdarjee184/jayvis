from backend.agent.engine.agent_engine import AgentEngine
from backend.agent.engine.models import AgentRequest
from backend.llm.providers.models import LLMRequest, LLMResponse


class RecordingProvider:
    def __init__(self) -> None:
        self.requests: list[LLMRequest] = []

    def generate(self, request: LLMRequest) -> LLMResponse:
        self.requests.append(request)
        return LLMResponse(text="assistant response")


def test_agent_engine_delegates_to_provider() -> None:
    provider = RecordingProvider()
    engine = AgentEngine(llm_provider=provider)

    response = engine.respond(AgentRequest(message="Hello"))

    assert provider.requests == [LLMRequest(prompt="Hello")]
    assert response.message == "assistant response"
