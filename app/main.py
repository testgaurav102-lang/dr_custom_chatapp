from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.core.config import settings
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1")


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception handler: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal server error: {str(exc)}"}
    )


@app.get("/")
def root():
    return {"message": "LangGraph MCP FastAPI Document Agent"}


@app.get("/health")
def health():
    """Health check endpoint for debugging"""
    try:
        from app.core.llm_client import get_llm_client
        client = get_llm_client()
        return {
            "status": "ok",
            "message": "Backend is running",
            "app_name": settings.APP_NAME,
            "app_version": settings.APP_VERSION,
            "llm_model": settings.MODEL_NAME,
            "llm_client": "initialized" if client else "failed"
        }
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return {
            "status": "error",
            "message": f"Health check failed: {str(e)}",
            "app_name": settings.APP_NAME
        }
