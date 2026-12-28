"""API v1 router."""
from fastapi import APIRouter

from app.api.v1 import health, plugins, auth
from app.api.v1 import context_pack

api_router = APIRouter()
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(auth.router, prefix="", tags=["auth"])
api_router.include_router(plugins.router, prefix="", tags=["plugins", "audit", "context", "gtm"])
api_router.include_router(context_pack.router, prefix="/context-pack", tags=["company-context-pack"])
