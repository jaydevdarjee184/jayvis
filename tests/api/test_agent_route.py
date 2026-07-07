from fastapi.testclient import TestClient

from backend.agent.engine.agent_engine import AgentEngine
from backend.config.settings import Settings
from backend.llm.providers.exceptions import ProviderExecutionError
from backend.llm.providers.models import LLMRequest, LLMResponse
from backend.main import create_app


def test_agent_message_endpoint_returns_fake_provider_response() -> None:
    app = create_app(
        Settings(
            app_name="JAYVIS Test",
            environment="test",
            api_prefix="/api/v1",
            llm_provider="fake",
        )
    )
    client = TestClient(app)

    response = client.post("/api/v1/agent/messages", json={"message": "Hello"})

    assert response.status_code == 200
    assert response.json() == {"message": "JAYVIS received: Hello"}


def test_agent_message_endpoint_rejects_empty_message() -> None:
    app = create_app(
        Settings(
            app_name="JAYVIS Test",
            environment="test",
            api_prefix="/api/v1",
            llm_provider="fake",
        )
    )
    client = TestClient(app)

    response = client.post("/api/v1/agent/messages", json={"message": ""})

    assert response.status_code == 422


def test_agent_message_endpoint_reports_provider_configuration_errors() -> None:
    app = create_app(
        Settings(
            app_name="JAYVIS Test",
            environment="test",
            api_prefix="/api/v1",
            llm_provider="openai",
            openai_api_key=None,
        )
    )
    client = TestClient(app, raise_server_exceptions=False)

    response = client.post("/api/v1/agent/messages", json={"message": "Hello"})

    assert response.status_code == 500
    assert response.json() == {
        "detail": "The selected model provider is not configured correctly."
    }


def test_agent_message_endpoint_reports_provider_execution_errors() -> None:
    class FailingProvider:
        def generate(self, request: LLMRequest) -> LLMResponse:
            raise ProviderExecutionError("Provider failed.")

    app = create_app(
        Settings(
            app_name="JAYVIS Test",
            environment="test",
            api_prefix="/api/v1",
            llm_provider="fake",
        )
    )
    app.dependency_overrides.clear()

    from backend.api.dependencies import get_agent_engine

    app.dependency_overrides[get_agent_engine] = lambda: AgentEngine(
        llm_provider=FailingProvider()
    )
    client = TestClient(app, raise_server_exceptions=False)

    response = client.post("/api/v1/agent/messages", json={"message": "Hello"})

    assert response.status_code == 502
    assert response.json() == {
        "detail": "The selected model provider failed to complete the request."
    }
