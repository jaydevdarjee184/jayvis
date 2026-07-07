import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from backend.llm.providers.exceptions import ProviderConfigurationError, ProviderExecutionError

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(ProviderConfigurationError)
    def handle_provider_configuration_error(
        request: Request,
        exc: ProviderConfigurationError,
    ) -> JSONResponse:
        logger.error(
            "provider_configuration_error",
            extra={"path": request.url.path},
            exc_info=exc,
        )
        return JSONResponse(
            status_code=500,
            content={"detail": "The selected model provider is not configured correctly."},
        )

    @app.exception_handler(ProviderExecutionError)
    def handle_provider_execution_error(
        request: Request,
        exc: ProviderExecutionError,
    ) -> JSONResponse:
        logger.error("provider_execution_error", extra={"path": request.url.path}, exc_info=exc)
        return JSONResponse(
            status_code=502,
            content={"detail": "The selected model provider failed to complete the request."},
        )

    @app.exception_handler(Exception)
    def handle_unexpected_error(request: Request, exc: Exception) -> JSONResponse:
        logger.exception("unexpected_error", extra={"path": request.url.path})
        return JSONResponse(status_code=500, content={"detail": "Unexpected server error."})
