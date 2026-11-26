import time

import httpx
from fastapi import APIRouter
from app.core.config import get_settings

router = APIRouter(tags=["Health"])
settings = get_settings()


@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "app_name": settings.APP_NAME,
        "env": settings.APP_ENV,
        "gateway": "9router",
        "model": settings.LLM_MODEL,
    }


@router.get("/health/ready")
async def readiness_check():
    """Report whether the configured 9router gateway is reachable."""
    base_url = settings.LLM_BASE_URL.rstrip("/")
    headers = {"Accept": "application/json"}
    if settings.LLM_API_KEY:
        headers["Authorization"] = f"Bearer {settings.LLM_API_KEY}"

    started_at = time.monotonic()
    gateway = {
        "configured": bool(base_url and settings.LLM_MODEL),
        "reachable": False,
        "latency_ms": None,
    }

    try:
        async with httpx.AsyncClient(timeout=min(settings.LLM_TIMEOUT, 5.0)) as client:
            response = await client.get(f"{base_url}/models", headers=headers)

        gateway["reachable"] = response.is_success
        gateway["status_code"] = response.status_code
    except httpx.HTTPError:
        gateway["status_code"] = None
    finally:
        gateway["latency_ms"] = int((time.monotonic() - started_at) * 1000)

    return {
        "status": "ready" if gateway["reachable"] else "degraded",
        "app_name": settings.APP_NAME,
        "gateway": gateway,
        "model": settings.LLM_MODEL,
    }
