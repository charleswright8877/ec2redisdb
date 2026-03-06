from redis import Redis
import logging

logging.basicConfig(level=logging.INFO)
redis = Redis(host='lols-redis-cache-qa23wt.serverless.euw2.cache.amazonaws.com:6379', port=6379,
              decode_responses=True, ssl=False, username='default', password='default')

if redis.ping():
    logging.info("Connected to Redis")