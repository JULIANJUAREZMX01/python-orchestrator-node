"""Report generation and retrieval endpoints"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse, StreamingResponse

router = APIRouter()


@router.get("/formats")
async def available_formats():
    """Get available report formats"""
    return {
        "formats": ["json", "html", "pdf", "markdown"],
        "default": "json",
    }


@router.get("/{audit_id}")
async def get_report(audit_id: str, format: str = "json"):
    """Get audit report in specified format"""
    if format not in ["json", "html", "pdf", "markdown"]:
        raise HTTPException(status_code=400, detail=f"Unsupported format: {format}")

    # TODO: Load and return report from storage
    return {
        "audit_id": audit_id,
        "format": format,
        "status": "report_not_found",
    }


@router.get("/{audit_id}/download")
async def download_report(audit_id: str, format: str = "pdf"):
    """Download report file"""
    # TODO: Generate and stream report file
    return {"message": f"Report download for {audit_id} in {format}"}


@router.get("/")
async def list_reports(limit: int = 20):
    """List available reports"""
    return {
        "reports": [],
        "total": 0,
        "limit": limit,
    }
