from fastapi import FastAPI
from routes.search import router as search_router
from routes.artists import router as artists_router
from routes.albums import router as albums_router
from routes.playlists import router as playlists_router
from routes.tracks import router as tracks_router
from routes.radio import router as radio_router
from routes.lyrics import router as lyrics_router
from routes.charts import router as charts_router
from routes.discover import router as discover_router

app = FastAPI(
    title="Fast YTM API",
    version="1.0.0"
)

app.include_router(search_router)
app.include_router(artists_router)
app.include_router(albums_router)
app.include_router(playlists_router)
app.include_router(tracks_router)
app.include_router(radio_router)
app.include_router(lyrics_router)
app.include_router(charts_router)
app.include_router(discover_router)

@app.get("/")
async def root():
    return {
        "service": "ytmusic-api",
        "status": "running"
    }

@app.get("/health")
async def health():
    return {
        "status": "ok"
    }