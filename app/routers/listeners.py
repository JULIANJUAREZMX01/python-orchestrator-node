"""Social listeners — event streaming endpoints"""

from fastapi import APIRouter, WebSocket

router = APIRouter()


@router.get("/status")
async def listener_status():
    """Get listener status"""
    return {
        "social_listener": {
            "status": "operational",
            "sources": ["twitter", "slack", "github"],
            "events_today": 0,
        }
    }


@router.websocket("/stream")
async def websocket_events(websocket: WebSocket):
    """WebSocket stream for real-time events"""
    await websocket.accept()
    try:
        while True:
            # TODO: Stream events from social_listener
            data = await websocket.receive_text()
            await websocket.send_text(f"Echo: {data}")
    except Exception:
        pass


@router.get("/events")
async def get_recent_events(limit: int = 50):
    """Get recent events"""
    return {
        "events": [],
        "total": 0,
        "limit": limit,
    }


@router.post("/sources/{source}/enable")
async def enable_source(source: str):
    """Enable a listener source"""
    return {"source": source, "status": "enabled"}


@router.post("/sources/{source}/disable")
async def disable_source(source: str):
    """Disable a listener source"""
    return {"source": source, "status": "disabled"}
