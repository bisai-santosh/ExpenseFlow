
from redis.exceptions import RedisError
from pydantic import ValidationError

from app.core.redis import redis_client
from app.core.config import settings
from app.ai.schemas.spending_insights import (
    SpendingInsightsResponse
)

from datetime import datetime
from zoneinfo import ZoneInfo

def build_cache_key(user_id: int, month: str) -> str:
    return f"spending_insights:{user_id}:{month}"


def get_cached_insights(cache_key: str):
    try:
        cached_data = redis_client.get(cache_key)

        if cached_data:
            return SpendingInsightsResponse.model_validate_json(
                cached_data
            )

        return None

    except (RedisError, ValidationError) as exc:
        print(f"Cache retrieval failed: {exc}")
        return None


def cache_insights(
    cache_key: str,
    insights: SpendingInsightsResponse
):
    try:
        redis_client.setex(
            cache_key,
            settings.AI_INSIGHTS_CACHE_TTL,
            insights.model_dump_json()
        )

    except RedisError as exc:
        print(f"Cache storage failed: {exc}")


def invalidate_spending_insights(user_id: int):

    month = datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).strftime("%Y-%m")

    cache_key = build_cache_key(user_id, month)

    try:
        deleted = redis_client.delete(cache_key)

        print(
            f"Cache invalidated: {cache_key}, "
            f"Deleted: {deleted}"
        )

    except RedisError as exc:
        print(f"Cache invalidation failed: {exc}")
