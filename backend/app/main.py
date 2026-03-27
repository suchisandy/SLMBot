from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager

from app.config import settings
from app.api.routes import router as api_router
from app.api import admin_routes, phi3_routes, phi3_routes_simple, voice_routes
from app.api.phi3_routes_simple import router as phi3_router
from app.api.admin_routes import router as admin_router
from app.api.call_center_simple import call_center_router
from app.api.voice_routes import router as voice_router


def create_app() -> FastAPI:
    app = FastAPI(title="SLMBot API", version="0.1.0")

    origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins if origins else ["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router)
    app.include_router(admin_router)
    app.include_router(phi3_router)
    app.include_router(call_center_router)
    app.include_router(voice_router)

    # Mount static files to serve frontend (mount after API routes)
    import os
    frontend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../frontend"))
    app.mount("/static", StaticFiles(directory=frontend_path, html=True), name="static")

    @app.on_event("startup")
    async def startup_event():
        print("SLMBot API started successfully!")
        print("Phi-3 Mini integration ACTIVATED")
        print("Backend ready for connections")

    return app


app = create_app()
