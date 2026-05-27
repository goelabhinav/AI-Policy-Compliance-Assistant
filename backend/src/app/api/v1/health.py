from typing import Any

from fastapi import APIRouter, Request

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check(request: Request) -> dict[str, Any]:
    """Check the health of the application and its dependencies."""
    app = request.app

    db_status = "disconnected"
    qdrant_status = "disconnected"

    # Check database connectivity
    db_engine = getattr(app.state, "db_engine", None)
    if db_engine is not None:
        try:
            from sqlalchemy import text

            async with db_engine.connect() as conn:
                await conn.execute(text("SELECT 1"))
            db_status = "connected"
        except Exception:
            db_status = "disconnected"

    # Check Qdrant connectivity
    qdrant_client = getattr(app.state, "qdrant_client", None)
    if qdrant_client is not None:
        try:
            await qdrant_client.get_collections()
            qdrant_status = "connected"
        except Exception:
            qdrant_status = "disconnected"

    return {
        "status": "ok",
        "version": "0.1.0",
        "dependencies": {
            "database": db_status,
            "qdrant": qdrant_status,
        },
    }
