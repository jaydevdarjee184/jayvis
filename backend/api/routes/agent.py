import logging
from typing import Annotated

from fastapi import APIRouter, Depends

from backend.agent.engine.agent_engine import AgentEngine
from backend.agent.engine.models import AgentRequest, AgentResponse
from backend.api.dependencies import get_agent_engine

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/agent", tags=["agent"])


@router.post("/messages", response_model=AgentResponse)
def create_agent_message(
    request: AgentRequest,
    agent_engine: Annotated[AgentEngine, Depends(get_agent_engine)],
) -> AgentResponse:
    logger.info("agent_message_http_request_received")
    return agent_engine.respond(request)
