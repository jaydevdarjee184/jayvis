import logging
from typing import Annotated

from fastapi import Depends

from backend.agent.engine.agent_engine import AgentEngine
from backend.config.settings import Settings, get_settings
from backend.llm.providers.base import LLMProvider
from backend.llm.providers.fake import FakeLLMProvider
from backend.llm.providers.openai import OpenAIProvider

logger = logging.getLogger(__name__)


def get_llm_provider(settings: Annotated[Settings, Depends(get_settings)]) -> LLMProvider:
    logger.info("llm_provider_selected", extra={"provider": settings.llm_provider})

    if settings.llm_provider == "fake":
        return FakeLLMProvider()

    return OpenAIProvider(
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url,
        model=settings.openai_model,
    )


def get_agent_engine(
    llm_provider: Annotated[LLMProvider, Depends(get_llm_provider)],
) -> AgentEngine:
    return AgentEngine(llm_provider=llm_provider)
