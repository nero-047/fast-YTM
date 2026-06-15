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
    prefix="/radio",
    tags=["Radio"]
)


@router.get("/{video_id}")
async def get_radio(
    video_id: str,
    ytmusic: YTMusicClient = Depends(
        get_ytmusic
    )
):

    cache_key = f"radio:{video_id}"

    cached = get_cache(
        cache_key
    )

    if cached:
        return cached

    result = ytmusic.get_radio(
        video_id
    )

    set_cache(
        cache_key,
        result,
        3600
    )

    return result