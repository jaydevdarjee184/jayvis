from backend.llm.providers.fake import FakeLLMProvider
from backend.llm.providers.models import LLMRequest


def test_fake_provider_returns_deterministic_response() -> None:
    provider = FakeLLMProvider()

    response = provider.generate(LLMRequest(prompt="Hello"))

    assert response.text == "JAYVIS received: Hello"
