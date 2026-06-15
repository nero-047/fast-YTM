import json

from core.redis import redis_client


def get_cache(key: str):
    data = redis_client.get(key)

    if not data:
        return None

    return json.loads(data)


def set_cache(
    key: str,
    value,
    ttl: int
):
    redis_client.setex(
        key,
        ttl,
        json.dumps(value)
    )