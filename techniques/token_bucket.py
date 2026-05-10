import threading
import time

class TokenLimiter:
    def __init__(self, bucket_size, rate):
        self.rate = rate
        self.bucket_size = bucket_size
        self.last_time = time.time()
        self.coins = bucket_size
    
    def check_if_valid(self):
        passed_time = time.time() - self.last_time
        self.coins = min(self.rate * passed_time, self.bucket_size)
        self.last_time = time.time()
        if self.coins > 1:
            self.coins -= 1
            return True
        return False
    
    def get_coins(self):
        return self.coins
        
    