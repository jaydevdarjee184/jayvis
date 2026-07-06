from fastapi import FastAPI

from backend.api.routes.health import router as health_router
from backend.config.settings import Settings, get_settings


def create_app(settings: Settings | None = None) -> FastAPI:
    app_settings = settings or get_settings()
    app = FastAPI(title=app_settings.app_name)

    if settings is not None:
        app.dependency_overrides[get_settings] = lambda: app_settings

    app.include_router(health_router, prefix=app_settings.api_prefix)
    return app


app = create_app()
