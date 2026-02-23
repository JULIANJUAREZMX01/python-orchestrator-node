"""
python-orchestrator-node — REST API Hub
Orchestrates audits, listeners, and reporters
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import yaml
from loguru import logger

from app.config import settings
from app.routers import audits, listeners, reports, health

# Load configurations
with open("tool_registry.yaml") as f:
    TOOL_REGISTRY = yaml.safe_load(f)

with open("audit_profiles.yaml") as f:
    AUDIT_PROFILES = yaml.safe_load(f)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    logger.info("🚀 python-orchestrator-node starting...")
    logger.info(f"Tools available: {len(TOOL_REGISTRY.get('tools', {}))}")
    logger.info(f"Profiles available: {len(AUDIT_PROFILES.get('profiles', {}))}")
    yield
    logger.info("⏹️  Shutting down...")


app = FastAPI(
    title="python-orchestrator-node",
    description="Modular audit orchestrator with multi-format reports",
    version="0.1.0",
    lifespan=lifespan,
)


# Include routers
app.include_router(health.router, prefix="/api/health", tags=["health"])
app.include_router(audits.router, prefix="/api/audits", tags=["audits"])
app.include_router(listeners.router, prefix="/api/listeners", tags=["listeners"])
app.include_router(reports.router, prefix="/api/reports", tags=["reports"])


@app.get("/")
async def root():
    """Root endpoint — system overview"""
    return {
        "service": "python-orchestrator-node",
        "version": "0.1.0",
        "status": "operational",
        "tools": list(TOOL_REGISTRY.get("tools", {}).keys()),
        "profiles": list(AUDIT_PROFILES.get("profiles", {}).keys()),
        "documentation": "/docs",
    }


@app.get("/api/registry")
async def get_registry():
    """Get tool registry"""
    return TOOL_REGISTRY


@app.get("/api/profiles")
async def get_profiles():
    """Get audit profiles"""
    return AUDIT_PROFILES


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )
