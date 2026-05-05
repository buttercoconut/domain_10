"""FastAPI application entry point."""

from fastapi import FastAPI
from .database import Base, engine
from .routes.package_tour import router as package_tour_router

app = FastAPI(title="Package Tour API")

# Create tables on startup
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

app.include_router(package_tour_router)

# Simple health check
@app.get("/health")
def health():
    return {"status": "ok"}
