import logging

from backend.llm.providers.models import LLMRequest, LLMResponse

logger = logging.getLogger(__name__)


class FakeLLMProvider:
    """Deterministic provider for local development and tests."""

    def generate(self, request: LLMRequest) -> LLMResponse:
        logger.info("fake_provider_generate")
        return LLMResponse(text=f"JAYVIS received: {request.prompt}")
