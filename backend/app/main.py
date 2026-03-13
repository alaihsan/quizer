from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio

from app.core.config import settings
from app.core.database import init_db, close_db
from app.routers import auth_router, users_router, quizzes_router


def create_application() -> FastAPI:
    """Create and configure FastAPI application"""
    
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version="0.1.0",
        description="Quizera API - Async FastAPI Backend for Quizizz Clone",
        docs_url="/docs",
        redoc_url="/redoc",
    )
    
    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include routers
    app.include_router(auth_router, prefix=settings.API_V1_PREFIX)
    app.include_router(users_router, prefix=settings.API_V1_PREFIX)
    app.include_router(quizzes_router, prefix=settings.API_V1_PREFIX)
    
    # Startup event
    @app.on_event("startup")
    async def on_startup():
        await init_db()
    
    # Shutdown event
    @app.on_event("shutdown")
    async def on_shutdown():
        await close_db()
    
    @app.get("/")
    async def root():
        return {
            "message": "Welcome to Quizera API",
            "status": "running",
            "docs": "/docs",
        }
    
    @app.get("/health")
    async def health_check():
        return {"status": "healthy"}
    
    return app


app = create_application()
