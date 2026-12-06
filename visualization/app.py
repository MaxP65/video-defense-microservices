import hashlib
from pathlib import Path

from fastapi import HTTPException, Request
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from starlette.concurrency import run_in_threadpool

from common import application, call


app = application("visualization")
app.mount("/assets", StaticFiles(directory="visualization/static"), name="assets")


@app.get("/", response_class=HTMLResponse)
def index():
    html = Path("visualization/index.html").read_text("utf-8")
    for name in ("style.css", "app.js"):
        version = hashlib.sha256(
            Path("visualization/static", name).read_bytes()
        ).hexdigest()[:10]
        html = html.replace(f"/assets/{name}", f"/assets/{name}?v={version}")
    return html


@app.api_route("/api/{path:path}", methods=["GET", "POST"])
async def proxy(path: str, request: Request):
    allowed = {
        "auth",
        "status",
        "settings",
        "sources",
        "collect",
        "videos",
        "batch",
        "models",
        "runs",
        "experiments",
    }
    if path.split("/")[0] not in allowed:
        raise HTTPException(404, "unknown scenario")
    content = await request.body()
    response = await run_in_threadpool(
        call,
        "master",
        request.method,
        "/" + path,
        content=content,
        params=request.query_params,
        headers={
            "content-type": "application/json",
            "cookie": request.headers.get("cookie", ""),
        },
    )
    return Response(
        response.content,
        status_code=response.status_code,
        headers={
            key: value
            for key, value in response.headers.items()
            if key
            in {"content-type", "content-disposition", "set-cookie", "cache-control"}
        },
    )
