from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.api import api_router
from app.core.config import settings
from app.core.logging import setup_logging


def create_application() -> FastAPI:
    """
    Application factory.
    Helps with testing, scalability, and clean startup.
    """
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        description="Fabbit – Production-level e-commerce platform for 3D printed items",
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # setup logging 
    setup_logging()

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.BACKEND_CORS_ORIGINS,
        allow_credentials=True,
        allow_Methods=["*"],
        allow_headers=["*"]
        )
    
    # API router
    app.include_router(api_router,prefix="/api/v1")
    
    return app

app=create_application()

@app.get("/",tags=["Health"])
def health_check():
    return {
        "status": "ok",
        "project": settings.PROJECT_NAME,
        "version": settings.VERSION,
    }