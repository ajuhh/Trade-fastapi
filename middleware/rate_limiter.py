from fastapi import Request, HTTPException
import time

RATE_LIMIT = 5
WINDOW = 60
client_requests = {}

def rate_limiter(request: Request):
    ip = request.client.host
    now = time.time()

    timestamps = client_requests.get(ip, [])
    timestamps = [t for t in timestamps if now - t < WINDOW]

    if len(timestamps) >= RATE_LIMIT:
        raise HTTPException(status_code=429, detail="Too many requests. Try again later.")

    timestamps.append(now)
    client_requests[ip] = timestamps