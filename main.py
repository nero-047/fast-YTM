from fastapi import FastAPI
from app.routes.search import router as search_router

app = FastAPI(
    title="YTMusic API",
    version="1.0.0"
)

app.include_router(search_router)

@app.get("/")
async def root():
    return {
        "service": "ytmusic-api",
        "status": "running"
    }