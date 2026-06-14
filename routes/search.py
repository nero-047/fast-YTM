from fastapi import APIRouter, Depends

from app.core.dependencies import get_ytmusic
from app.clients.ytmusic_client import YTMusicClient

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/")
async def search(
    q: str,
    ytmusic: YTMusicClient = Depends(get_ytmusic)
):
    return ytmusic.search(q)