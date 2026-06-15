from fastapi import (
    APIRouter,
    Depends,
    Query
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
    prefix="/search",
    tags=["Search"]
)


@router.get("")
async def search(
    q: str,
    search_type: str | None = Query(
        None,
        alias="type"
    ),
    limit: int = Query(
        20,
        ge=1,
        le=50
    ),
    ytmusic: YTMusicClient = Depends(
        get_ytmusic
    )
):

    cache_key = (
        f"search:"
        f"{q.lower()}:"
        f"{search_type}:"
        f"{limit}"
    )

    cached = get_cache(cache_key)

    if cached:
        print("CACHE HIT")
        return cached

    print("CACHE MISS")

    result = ytmusic.search(
        query=q,
        search_type=search_type,
        limit=limit
    )

    set_cache(
        cache_key,
        result,
        1800
    )

    return result