from fastapi import FastAPI

from config.config import settings
from app.core.logging import configure_logging, get_logger
from app.core.middleware import RequestLoggingMiddleware

configure_logging(log_level=settings.log_level)
logger = get_logger(__name__)

app = FastAPI()
app.add_middleware(RequestLoggingMiddleware)


@app.get("/")
def index():
    logger.info("index_accessed")
    return {"message": "Enterprise AI Platform API"}

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }