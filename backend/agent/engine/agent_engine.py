import logging

from backend.agent.engine.models import AgentRequest, AgentResponse
from backend.llm.providers.base import LLMProvider
from backend.llm.providers.models import LLMRequest

logger = logging.getLogger(__name__)


class AgentEngine:
    """Coordinates the smallest JAYVIS agent request flow."""

    def __init__(self, llm_provider: LLMProvider) -> None:
        self._llm_provider = llm_provider

    def respond(self, request: AgentRequest) -> AgentResponse:
        logger.info("agent_request_started")
        llm_response = self._llm_provider.generate(LLMRequest(prompt=request.message))
        logger.info("agent_request_completed")
        return AgentResponse(message=llm_response.text)
