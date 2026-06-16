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
    prefix="/charts",
    tags=["Charts"]
)


@router.get("")
async def get_charts(
    country: str = "ZZ",
    ytmusic: YTMusicClient = Depends(get_ytmusic)
):

    cache_key = f"charts_{country}"

    cached = get_cache(
        cache_key
    )

    if cached:
        return cached

    result = ytmusic.get_charts(country=country)

    set_cache(
        cache_key,
        result,
        900
    )

    return result