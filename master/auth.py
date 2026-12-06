import hashlib
import hmac
import secrets
import time

from fastapi import APIRouter, HTTPException, Request, Response
from pydantic import BaseModel, Field

from common import CONFIG


router = APIRouter(prefix="/auth", tags=["auth"])
sessions = {}
COOKIE = "vcr_session"


class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=128)


def current_user(request):
    token = request.cookies.get(COOKIE)
    session = sessions.get(token)
    if session is None or session[1] <= time.time():
        sessions.pop(token, None)
        return None
    username = session[0]
    user = CONFIG["auth"]["users"].get(username)
    if user is None or user["role"] not in {"researcher", "viewer"}:
        return None
    return {"username": username, "role": user["role"]}


def authorize(request: Request):
    if request.url.path in {"/health", "/auth/login", "/auth/logout"}:
        return
    user = current_user(request)
    if user is None:
        raise HTTPException(401, "authentication required")
    if (
        request.method not in {"GET", "HEAD", "OPTIONS"}
        and user["role"] != "researcher"
    ):
        raise HTTPException(403, "researcher role required")
    request.state.user = user


@router.post("/login")
def login(body: LoginRequest, response: Response):
    user = CONFIG["auth"]["users"].get(body.username)
    salt = bytes.fromhex(user["salt"]) if user else bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", body.password.encode(), salt, 300_000).hex()
    if not user or not hmac.compare_digest(digest, user["password_hash"]):
        raise HTTPException(401, "invalid username or password")
    now = time.time()
    for token, session in list(sessions.items()):
        if session[1] <= now:
            sessions.pop(token, None)
    token = secrets.token_urlsafe(32)
    lifetime = CONFIG["auth"]["session_hours"] * 3600
    sessions[token] = (body.username, now + lifetime)
    response.set_cookie(
        COOKIE, token, max_age=lifetime, httponly=True, samesite="strict"
    )
    response.headers["Cache-Control"] = "no-store"
    return {"username": body.username, "role": user["role"]}


@router.get("/me")
def me(request: Request, response: Response):
    response.headers["Cache-Control"] = "no-store"
    return request.state.user


@router.post("/logout", status_code=204)
def logout(request: Request, response: Response):
    sessions.pop(request.cookies.get(COOKIE), None)
    response.delete_cookie(COOKIE, httponly=True, samesite="strict")
