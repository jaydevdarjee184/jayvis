from fastapi.testclient import TestClient

from backend.config.settings import Settings
from backend.main import create_app


def test_health_endpoint_returns_application_status() -> None:
    app = create_app(
        Settings(
            app_name="JAYVIS Test",
            environment="test",
            api_prefix="/api/v1",
        )
    )
    client = TestClient(app)

    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "app_name": "JAYVIS Test",
        "environment": "test",
    }
