# py-rate-limiter

This is a simple Flask server to experiment with different rate limiting techniques. It's not a big project—just a playground to see how basic rate limiting works in Python. No need to clone or set up anything fancy; it's just for curiosity and learning.

## How it works
- The server uses Flask and lets you try out different rate limiting algorithms by switching a single line in `main.py`.
- When you make a request to the server, it checks if you're allowed based on the selected rate limiter. If you exceed the limit, you get a 429 error.
- The `/` endpoint returns a simple JSON with a username, theme, and the current token/count for the limiter.

## Flow
1. **Request comes in** → Flask's `before_request` calls the selected limiter's `check_if_valid()`.
2. **Limiter checks** if the request should be allowed (based on time, tokens, or logs).
3. **If allowed**: request proceeds, and `/` returns info + limiter state.
4. **If not allowed**: returns HTTP 429 (Too Many Requests).

## What each file does
- **main.py**: The Flask app. You can switch between different rate limiting techniques by changing which limiter is assigned to `r`.
- **techniques/fixed_window.py**: Implements the Fixed Window rate limiting algorithm using Redis. Counts requests per time window per IP.
- **techniques/leaky_bucket.py**: Implements the Leaky Bucket algorithm. Controls the rate by leaking tokens over time.
- **techniques/sliding_window_log.py**: Implements the Sliding Window Log algorithm using Redis. Tracks timestamps of requests and allows only a certain number in a moving window.
- **techniques/token_bucket.py**: Implements the Token Bucket algorithm. Refills tokens over time and allows requests if tokens are available.

## Why these files?
Each file is just a different way to limit requests. You can swap them in `main.py` to see how each works in practice.

## Requirements
- Python 3
- Flask
- Redis (for some algorithms)

## Running
1. Install dependencies
2. Make sure Redis is running (for Fixed Window and Sliding Window Log).
3. Run the server: `python main.py`
4. Try hitting the `/` endpoint and see how the limiter responds!

---
This is just for fun and learning. Tweak, break, and play around with the code!
