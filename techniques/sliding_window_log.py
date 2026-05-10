from time import time
import redis

class SlidingWindowLog:
    def __init__(self, rate, timeframe):
        self.rate = rate
        self.timeframe = timeframe
        self.r = redis.Redis(host='localhost', port=6379, db=0)
        self.key = "limiter_sliding_log"
    
    def check_if_valid(self):
        now = time()
        diff = now - self.timeframe
        self.r.zremrangebyscore(self.key, 0, diff)
        
        if self.r.zcard(self.key) >= self.rate:
            return False
        self.r.zadd(self.key, {now:now})
        return True
    
    def check_size(self):
        return self.r.zcard(self.key)
        
        