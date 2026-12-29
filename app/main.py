from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.agents.agent import initialize_agent, reset_agent
from app.api.routes import router
from app.core.auth import auth_client_scope
from app.core.config import get_settings
from app.core.exceptions import unhandled_exception_handler
from app.database.checkpointer import checkpoint_scope
from app.database.connection import close_database_connection
from app.schemas.chat import HealthResponse

STATIC_DIR = Path(__file__).resolve().parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Manage application resources."""

    try:
        async with auth_client_scope():
            async with checkpoint_scope() as checkpointer:
                initialize_agent(checkpointer)

                try:
                    yield

                finally:
                    reset_agent()

    finally:
        await close_database_connection()


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""

    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="An agentic travel planning assistant.",
        debug=False,
        lifespan=lifespan,
    )

    application.add_exception_handler(
        Exception,
        unhandled_exception_handler,
    )

    application.include_router(router)

    application.mount(
        "/static",
        StaticFiles(directory=STATIC_DIR),
        name="static",
    )

    @application.get(
        "/health",
        response_model=HealthResponse,
        tags=["Health"],
    )
    async def health_check() -> HealthResponse:
        """Return the application liveness status."""

        return HealthResponse(
            version=settings.app_version,
        )

    @application.get(
        "/",
        include_in_schema=False,
    )
    async def index() -> FileResponse:
        """Serve the TravelAssist AI frontend."""

        return FileResponse(STATIC_DIR / "index.html")

    @application.get(
        "/auth",
        include_in_schema=False,
    )
    async def auth_page() -> FileResponse:
        """Serve the authentication page."""

        return FileResponse(STATIC_DIR / "auth.html")

    return application


app = create_app()
