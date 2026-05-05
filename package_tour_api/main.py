from fastapi import FastAPI, Depends
from .database import get_db
from .routers.package_tour import router as package_tour_router

app = FastAPI()

app.include_router(package_tour_router, prefix="/package_tours", tags=["package_tours"])

@app.get("/health")
async def health():
    return {"status": "ok"}
