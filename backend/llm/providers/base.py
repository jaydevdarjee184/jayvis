from typing import Protocol

from backend.llm.providers.models import LLMRequest, LLMResponse


class LLMProvider(Protocol):
    """Contract implemented by all language model providers."""

    def generate(self, request: LLMRequest) -> LLMResponse:
        """Generate a model response for a single prompt."""
        ...
