import httpx
from core.config import settings

HEADERS = {
    "ngrok-skip-browser-warning": "true",
    "Content-Type": "application/json",
}


async def _get(endpoint: str) -> list[dict]:
    """Reusable GET helper for Django API"""
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(
            f"{settings.DJANGO_API_URL}/api{endpoint}",
            headers=HEADERS,
        )
        response.raise_for_status()
        return response.json()


async def get_incidents() -> list[dict]:
    return await _get("/incidents/")


async def get_residents() -> list[dict]:
    return await _get("/residents/")


async def get_evac_centers() -> list[dict]:
    return await _get("/evacuation-centers/")