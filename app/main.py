from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Financial Data Intelligence API",
    version="1.0.0",
    description="A FastAPI service for financial market data"
)

app.include_router(router)