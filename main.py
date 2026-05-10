from flask import Flask, abort
from techniques.token_bucket import TokenLimiter
from techniques.leaky_bucket import LeakyLimiter
from techniques.fixed_window import FixedWindowLimiter
from techniques.sliding_window_log import SlidingWindowLog


app = Flask(__name__)
# r = TokenLimiter(5, 3) 
# r = LeakyLimiter(5, 1) 
# r = FixedWindowLimiter(5, 15) 
r = SlidingWindowLog(5, 60) 

@app.before_request
def gather_request_data():
    if not r.check_if_valid():
        abort(429)
    

@app.get('/')
def home():
    return {
            "username": "abc",
            "theme": "user.theme",
            "tokens": r.check_size()
    }


if __name__ == "__main__":
    app.run(debug=True)