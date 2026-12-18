"""Minimal FastAPI entrypoint for the public portfolio preview.

Sample only; production modules omitted.
Real auth, domain routers, services, and employer-specific config are not included.
"""

from fastapi import FastAPI

from backend.app.routers import health, menus

app = FastAPI(
    title="Internal ERP Sample API",
    description="Sanitized FastAPI skeleton for portfolio preview. Full production API omitted.",
    version="0.1.0",
)

app.include_router(health.router)
app.include_router(menus.router)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "ERP sample API",
        "note": "sample only; production modules omitted",
    }
