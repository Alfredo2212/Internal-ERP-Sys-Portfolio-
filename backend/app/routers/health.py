"""Minimal health router stub.

Sample only; production modules omitted.
"""

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health_check() -> dict[str, str]:
    """Lightweight liveness probe for local demos."""
    return {"status": "ok", "service": "erp-sample-api"}
