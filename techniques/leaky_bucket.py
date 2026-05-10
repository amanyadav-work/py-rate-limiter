from time import time

class LeakyLimiter:
    def __init__(self, bucket_capacity, rate):
        self.bucket_capacity = bucket_capacity
        self.rate = rate
        self.time = time()
        self.tokens = 0
    
    def check_if_valid(self):
        diff = time() - self.time
        tokens_leaked = diff * self.rate
        self.tokens = round(max(0, self.tokens - tokens_leaked))
        self.time = time()
        if self.tokens < self.bucket_capacity:
            self.tokens += 1
            return True  
        return False
    
    def check_size(self):
        return self.tokens
        
    