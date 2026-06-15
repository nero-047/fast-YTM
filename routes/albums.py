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
    prefix="/albums",
    tags=["Albums"]
)


@router.get("/{album_id}")
async def get_album(
    album_id: str,
    ytmusic: YTMusicClient = Depends(
        get_ytmusic
    )
):

    cache_key = (
        f"album:{album_id}"
    )

    cached = get_cache(
        cache_key
    )

    if cached:
        return cached

    result = ytmusic.get_album(
        album_id
    )

    set_cache(
        cache_key,
        result,
        86400
    )

    return result