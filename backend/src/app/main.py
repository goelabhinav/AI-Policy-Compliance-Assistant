from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.middleware import RequestIDMiddleware, RequestLoggingMiddleware
from app.api.v1.router import api_v1_router
from app.config import settings
from app.core.errors import register_error_handlers
from app.core.logging import setup_logging


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Manage application startup and shutdown lifecycle."""
    # --- Startup ---
    setup_logging(
        log_level=settings.log_level,
        json_output=settings.app_env != "development",
    )

    # Initialize database engine
    from app.db.engine import create_db_engine

    engine = create_db_engine(settings.database_url)
    app.state.db_engine = engine

    # Initialize Qdrant client
    try:
        from qdrant_client import AsyncQdrantClient

        qdrant_client = AsyncQdrantClient(url=settings.qdrant_url)
        app.state.qdrant_client = qdrant_client
    except Exception:
        app.state.qdrant_client = None

    yield

    # --- Shutdown ---
    if app.state.db_engine is not None:
        await app.state.db_engine.dispose()

    if getattr(app.state, "qdrant_client", None) is not None:
        await app.state.qdrant_client.close()


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        debug=settings.debug,
        lifespan=lifespan,
    )

    # Middleware (order matters: first added = outermost)
    app.add_middleware(RequestLoggingMiddleware)
    app.add_middleware(RequestIDMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Error handlers
    register_error_handlers(app)

    # Routers
    app.include_router(api_v1_router)

    return app


app = create_app()
