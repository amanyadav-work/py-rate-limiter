import redis
from time import time
from flask import request

class FixedWindowLimiter:
    def __init__(self, rate, timeframe):
        self.rate = rate
        self.timeframe = timeframe
        self.redis = redis.Redis(host='localhost', port=6379, decode_responses=True)
    
    def check_if_valid(self):
        window_start = (time() // self.timeframe) * self.timeframe
        pipe = self.redis.pipeline()
        ip = request.remote_addr
        key = f"rate_limit:{ip}:{window_start}"
        
        pipe.incr(key)
        
        pipe.expire(key, self.timeframe)
        
        res = pipe.execute()
        if res:
            if res[0] <= self.rate:
                return True
            else:
                return False
        return False
                
          
    def check_size(self):
        window_start = (time() // self.timeframe ) * self.timeframe
        ip = request.remote_addr
        key = f"rate_limit:{ip}:{window_start}"
        return self.redis.get(key)