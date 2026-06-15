from fastapi import APIRouter, Depends

from core.dependencies import get_ytmusic
from clients.ytmusic_client import YTMusicClient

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