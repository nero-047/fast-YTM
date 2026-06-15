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
    prefix="/tracks",
    tags=["Tracks"]
)


@router.get("/{video_id}")
async def get_track(
    video_id: str,
    ytmusic: YTMusicClient = Depends(
        get_ytmusic
    )
):

    cache_key = f"track:{video_id}"

    cached = get_cache(
        cache_key
    )

    if cached:
        return cached

    result = ytmusic.get_track(
        video_id
    )

    set_cache(
        cache_key,
        result,
        21600
    )

    return result