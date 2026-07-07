import logging
from typing import Protocol

from openai import APIError, OpenAI, OpenAIError
from openai.types.chat import ChatCompletion

from backend.llm.providers.exceptions import ProviderConfigurationError, ProviderExecutionError
from backend.llm.providers.models import LLMRequest, LLMResponse

logger = logging.getLogger(__name__)


class OpenAIChatCompletionsClient(Protocol):
    def create_chat_completion(self, *, model: str, prompt: str) -> ChatCompletion:
        """Create a chat completion through an OpenAI-compatible API."""


class OpenAISDKChatCompletionsClient:
    """Small adapter around the official OpenAI SDK."""

    def __init__(self, *, api_key: str, base_url: str) -> None:
        self._client = OpenAI(api_key=api_key, base_url=base_url)

    def create_chat_completion(self, *, model: str, prompt: str) -> ChatCompletion:
        return self._client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
        )


class OpenAIProvider:
    """LLM provider for OpenAI-compatible chat-completions endpoints."""

    def __init__(
        self,
        *,
        api_key: str | None,
        base_url: str,
        model: str,
        client: OpenAIChatCompletionsClient | None = None,
    ) -> None:
        if not api_key:
            raise ProviderConfigurationError("OPENAI_API_KEY is required for the OpenAI provider.")

        self._model = model
        self._client = client or OpenAISDKChatCompletionsClient(api_key=api_key, base_url=base_url)

    def generate(self, request: LLMRequest) -> LLMResponse:
        logger.info("openai_provider_generate_started", extra={"model": self._model})

        try:
            completion = self._client.create_chat_completion(
                model=self._model,
                prompt=request.prompt,
            )
        except APIError as exc:
            logger.exception("openai_api_error", extra={"model": self._model})
            raise ProviderExecutionError("The model provider returned an API error.") from exc
        except OpenAIError as exc:
            logger.exception("openai_sdk_error", extra={"model": self._model})
            raise ProviderExecutionError("The model provider request failed.") from exc

        message = completion.choices[0].message.content
        if not message:
            raise ProviderExecutionError("The model provider returned an empty response.")

        logger.info("openai_provider_generate_completed", extra={"model": self._model})
        return LLMResponse(text=message)
