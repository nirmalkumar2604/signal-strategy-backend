# app/main.py

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import logging
from sqlalchemy import text

from app.api.strategy_controller import router as strategy_router
from app.core.strategy_registry import strategy_registry
from app.config.logging_config import setup_logging
from app.db.session import engine
from app.db.base import Base
from app.db import models

from app.middleware.request_logging import request_logging_middleware
from app.middleware.metrics_middleware import MetricsMiddleware
from app.exceptions.strategy_exception import AppException

from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from fastapi import Response

# --------------------------------------------------
# Logging
# --------------------------------------------------
setup_logging()
logger = logging.getLogger(__name__)

# --------------------------------------------------
# App
# --------------------------------------------------
app = FastAPI(
    title="Enterprise Strategy Engine",
    version="0.1.0",
)

# --------------------------------------------------
# Routers
# --------------------------------------------------
app.include_router(strategy_router)

# --------------------------------------------------
# Middleware
# --------------------------------------------------
app.middleware("http")(request_logging_middleware)
app.add_middleware(MetricsMiddleware)

# --------------------------------------------------
# ✅ GLOBAL EXCEPTION HANDLER (CRITICAL)
# --------------------------------------------------
@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    logger.warning(f"{exc.code}: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.code,
            "message": exc.message,
            "details": exc.details,
        },
    )

# --------------------------------------------------
# Startup / Shutdown
# --------------------------------------------------
@app.on_event("startup")
def startup_event():
    logger.info("Creating database tables (if not exist)...")
    Base.metadata.create_all(bind=engine)

@app.on_event("shutdown")
def shutdown_event():
    logger.info("Stopping all running strategies...")
    strategy_registry.stop_all()

# --------------------------------------------------
# Health
# --------------------------------------------------
@app.get("/health", tags=["System"])
def health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        db_status = "UP"
    except Exception:
        db_status = "DOWN"

    return {
        "service": "Enterprise Strategy Engine",
        "status": "UP",
        "database": db_status,
    }

# --------------------------------------------------
# Metrics
# --------------------------------------------------
@app.get("/metrics", tags=["System"])
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )