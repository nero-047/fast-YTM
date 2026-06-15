from fastapi import (
    APIRouter,
    Depends,
    HTTPException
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
    prefix="/lyrics",
    tags=["Lyrics"]
)


@router.get("/{video_id}")
async def get_lyrics(
    video_id: str,
    ytmusic: YTMusicClient = Depends(
        get_ytmusic
    )
):

    cache_key = (
        f"lyrics:{video_id}"
    )

    cached = get_cache(
        cache_key
    )

    if cached:
        return cached

    track = ytmusic.get_track(
        video_id
    )

    lyrics_browse_id = (
        track.get("lyrics")
    )

    if not lyrics_browse_id:
        raise HTTPException(
            status_code=404,
            detail="Lyrics not found"
        )

    lyrics = ytmusic.get_lyrics(
        lyrics_browse_id
    )

    set_cache(
        cache_key,
        lyrics,
        86400
    )

    return lyrics