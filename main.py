from fastapi import FastAPI

from src.logging_config import configure_logging
from src.middleware import ObservabilityMiddleware
from src.routes import router

configure_logging()

app = FastAPI(title="Production Observability System")
app.add_middleware(ObservabilityMiddleware)
app.include_router(router)
