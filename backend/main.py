"""FastAPI application entry point."""

from fastapi import FastAPI
from .routes import package_tour
from .database import Base, engine

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Package Tour API")

app.include_router(package_tour.router)

# Optional: health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok"}
