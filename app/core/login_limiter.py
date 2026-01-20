from fastapi import Request, HTTPException
from starlette.status import HTTP_429_TOO_MANY_REQUESTS
import time

# Simple in-memory rate limiter (por usuario)
LOGIN_ATTEMPTS = {}
MAX_ATTEMPTS = 5
WINDOW_SECONDS = 300

def check_login_attempts(username: str):
    now = time.time()
    attempts = LOGIN_ATTEMPTS.get(username, [])
    # Filtrar intentos fuera de la ventana
    attempts = [t for t in attempts if now - t < WINDOW_SECONDS]
    if len(attempts) >= MAX_ATTEMPTS:
        raise HTTPException(status_code=HTTP_429_TOO_MANY_REQUESTS, detail="Demasiados intentos de login. Intente más tarde.")
    attempts.append(now)
    LOGIN_ATTEMPTS[username] = attempts
