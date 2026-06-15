from fastapi import (
    APIRouter,
    Depends
)

from core.cache import (
    get_cache,
    set_cache
)

from core.dependencies import (
    get_ytmusic
)

from clients.ytmusic_client import (
    YTMusicClient
)

router = APIRouter(
    prefix="/playlists",
    tags=["Playlists"]
)


@router.get("/{playlist_id}")
async def get_playlist(
    playlist_id: str,
    ytmusic: YTMusicClient = Depends(
        get_ytmusic
    )
):

    cache_key = (
        f"playlist:{playlist_id}"
    )

    cached = get_cache(
        cache_key
    )

    if cached:
        return cached

    result = ytmusic.get_playlist(
        playlist_id
    )

    set_cache(
        cache_key,
        result,
        21600
    )

    return result