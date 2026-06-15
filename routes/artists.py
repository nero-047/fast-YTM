from fastapi import APIRouter

from core.cache import (
    get_cache,
    set_cache
)

from core.dependencies import (
    get_ytmusic
)

router = APIRouter(
    prefix="/artists",
    tags=["Artists"]
)


@router.get("/{artist_id}")
async def get_artist(
    artist_id: str
):

    cache_key = (
        f"artist:{artist_id}"
    )

    cached = get_cache(
        cache_key
    )

    if cached:
        return cached

    artist = (
        get_ytmusic()
        .get_artist(
            artist_id
        )
    )

    set_cache(
        cache_key,
        artist,
        86400
    )

    return artist