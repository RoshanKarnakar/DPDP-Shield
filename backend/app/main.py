
from fastapi import FastAPI

from app.api.database import router as database_router
from app.core.config import settings
from app.api.auth import router as auth_router
from app.api.admin import router as admin_router
from app.api.pii import router as pii_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "AI-powered privacy protection gateway "
        "for detecting and masking sensitive data."
    ),
    debug=settings.DEBUG,
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to DPDP Shield",
        "version": settings.APP_VERSION,
        "status": "running",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "DPDP Shield Backend",
    }


@app.get("/api/v1/system/info")
async def system_info():
    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": "development",
        "status": "operational",
    }


app.include_router(
    database_router,
    prefix=settings.API_PREFIX,
)
app.include_router(
    auth_router,
    prefix=f"{settings.API_PREFIX}/auth",
)
app.include_router(
    admin_router,
    prefix=f"{settings.API_PREFIX}/admin",
)
app.include_router(
    pii_router,
    prefix=settings.API_PREFIX,
)