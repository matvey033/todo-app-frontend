import json

from redis import Redis


class RedisCache:
    def __init__(self, redis_url: str, cache_ttl_sec: int | None = None):
        self.redis = Redis.from_url(redis_url, decode_responses=True)
        self.cache_ttl_sec = cache_ttl_sec

    def set(self, key, value) -> None:
        self.redis.set(key, json.dumps(value), ex=self.cache_ttl_sec)

    def get(self, key: str) -> dict | None:
        try:
            return json.loads(self.redis.get(key))
        except Exception:
            return None

    def delete(self, key: str) -> None:
        self.redis.delete(key)
