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
    prefix="/discover",
    tags=["Discover"]
)

@router.get("/moods")
async def get_moods(
    ytmusic: YTMusicClient = Depends(
        get_ytmusic
    )
):

    cache_key = "moods"

    cached = get_cache(
        cache_key
    )

    if cached:
        return cached

    result = (
        ytmusic
        .get_mood_categories()
    )

    set_cache(
        cache_key,
        result,
        86400
    )

    return result

@router.get(
    "/moods/{params}"
)
async def get_mood_playlists(
    params: str,
    ytmusic: YTMusicClient = Depends(
        get_ytmusic
    )
):

    cache_key = (
        f"mood:{params}"
    )

    cached = get_cache(
        cache_key
    )

    if cached:
        return cached

    result = (
        ytmusic
        .get_mood_playlists(
            params
        )
    )

    set_cache(
        cache_key,
        result,
        21600
    )

    return result