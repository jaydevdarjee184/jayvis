from fastapi import FastAPI

from backend.api.errors import register_exception_handlers
from backend.api.routes.agent import router as agent_router
from backend.api.routes.health import router as health_router
from backend.config.logging import configure_logging
from backend.config.settings import Settings, get_settings


def create_app(settings: Settings | None = None) -> FastAPI:
    configure_logging()
    app_settings = settings or get_settings()
    app = FastAPI(title=app_settings.app_name)

    if settings is not None:
        app.dependency_overrides[get_settings] = lambda: app_settings

    register_exception_handlers(app)
    app.include_router(agent_router, prefix=app_settings.api_prefix)
    app.include_router(health_router, prefix=app_settings.api_prefix)
    return app


app = create_app()
