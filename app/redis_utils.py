from dotenv import load_dotenv
from datetime import datetime

import redis
import os
import json

load_dotenv()

ALERTS_CACHE_KEY = "cache:inventory:alerts"
PERSONAL_LIMIT = 30
GLOBAL_LIMIT = 300

r = redis.from_url(os.getenv("REDIS_URL",default="redis://localhost:6379/0"),decode_responses=True)

def check_rate_limit(client_ip:str):
    try:
        today = datetime.now().strftime("%Y-%m-%d")
        ip_key = f"ratelimit:ip:{client_ip}:{today}"
        ip_count = r.incr(ip_key)
        if ip_count == 1:
            r.expire(ip_key,86400)

        global_key = f"ratelimit:global:{today}"
        global_count = r.incr(global_key)
        if global_count == 1:
            r.expire(global_key,86400)

        if ip_count > PERSONAL_LIMIT or global_count > GLOBAL_LIMIT:
            return True
        else:
            return False
    except redis.RedisError:
        return False

def get_cache(key:str):
    try:
        data = r.get(key)
        if data:
            return json.loads(data)
    except redis.RedisError:
        pass
    return None

def set_cache(key:str,data:any,ttl:int = 60):
    try:
        r.setex(key,ttl,json.dumps(data,ensure_ascii=False))
    except redis.RedisError:
        pass

def delete_cache(key:str):
    try:
        r.delete(key)
    except redis.RedisError:
        pass
        