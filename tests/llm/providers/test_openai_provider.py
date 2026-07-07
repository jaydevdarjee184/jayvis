from dataclasses import dataclass

import pytest
from openai.types.chat import ChatCompletion
from openai.types.chat.chat_completion import Choice
from openai.types.chat.chat_completion_message import ChatCompletionMessage

from backend.llm.providers.exceptions import ProviderConfigurationError, ProviderExecutionError
from backend.llm.providers.models import LLMRequest
from backend.llm.providers.openai import OpenAIProvider


@dataclass
class RecordingOpenAIClient:
    response_text: str | None = "OpenAI-compatible response"
    model: str | None = None
    prompt: str | None = None

    def create_chat_completion(self, *, model: str, prompt: str) -> ChatCompletion:
        self.model = model
        self.prompt = prompt
        return ChatCompletion(
            id="chatcmpl-test",
            choices=[
                Choice(
                    finish_reason="stop",
                    index=0,
                    message=ChatCompletionMessage(
                        role="assistant",
                        content=self.response_text,
                    ),
                )
            ],
            created=0,
            model=model,
            object="chat.completion",
        )


def test_openai_provider_uses_configured_model_and_prompt() -> None:
    client = RecordingOpenAIClient()
    provider = OpenAIProvider(
        api_key="test-key",
        base_url="https://example.test/v1",
        model="test-model",
        client=client,
    )

    response = provider.generate(LLMRequest(prompt="Hello"))

    assert client.model == "test-model"
    assert client.prompt == "Hello"
    assert response.text == "OpenAI-compatible response"


def test_openai_provider_requires_api_key() -> None:
    with pytest.raises(ProviderConfigurationError):
        OpenAIProvider(
            api_key=None,
            base_url="https://example.test/v1",
            model="test-model",
            client=RecordingOpenAIClient(),
        )


def test_openai_provider_rejects_empty_provider_response() -> None:
    provider = OpenAIProvider(
        api_key="test-key",
        base_url="https://example.test/v1",
        model="test-model",
        client=RecordingOpenAIClient(response_text=None),
    )

    with pytest.raises(ProviderExecutionError):
        provider.generate(LLMRequest(prompt="Hello"))
