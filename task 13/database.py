
import redis

# Connect to Redis server
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

# Test Redis connection
def check_redis_connection():
    try:
        return redis_client.ping()
    except redis.exceptions.ConnectionError:
        return False
