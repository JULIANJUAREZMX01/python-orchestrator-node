"""Health check endpoint"""

from fastapi import APIRouter
from datetime import datetime

router = APIRouter()


@router.get("/status")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "python-orchestrator-node",
        "version": "0.1.0",
    }


@router.get("/ready")
async def readiness_check():
    """Readiness check for Kubernetes/Docker"""
    return {
        "ready": True,
        "timestamp": datetime.now().isoformat(),
    }
