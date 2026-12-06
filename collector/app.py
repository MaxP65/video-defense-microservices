import hashlib
import json
from pathlib import Path

import httpx
from fastapi import HTTPException, Query
from pydantic import BaseModel

from common import CONFIG, application, call, records, save


app = application("collector")


class ImportRequest(BaseModel):
    source_id: str


@app.get("/sources")
def sources():
    return CONFIG["collector"].get("sources", [])


@app.post("/collect/remote")
def collect_remote(body: ImportRequest):
    source = next((v for v in sources() if v["id"] == body.source_id), None)
    if source is None:
        raise HTTPException(404, "unknown external source")
    existing = records("videos")
    if any(
        v["group"] == source["group"] and v["split"] != source["split"]
        for v in existing
    ):
        raise HTTPException(409, "source group belongs to another split")
    content = bytearray()
    try:
        with httpx.stream(
            "GET", source["url"], follow_redirects=True, timeout=30
        ) as response:
            response.raise_for_status()
            for chunk in response.iter_bytes():
                content.extend(chunk)
                if len(content) > CONFIG["storage"]["max_file_mb"] * 1024**2:
                    raise HTTPException(413, "source video is too large")
    except httpx.HTTPError as error:
        raise HTTPException(
            502, "external source unavailable; try again later"
        ) from error
    if not content:
        raise HTTPException(422, "source video is empty")
    digest = hashlib.sha256(content).hexdigest()
    duplicate = next(
        (
            v
            for v in existing
            if v["sha256"] == digest
            or (
                v.get("path") == source["filename"]
                and v.get("group") == source["group"]
            )
        ),
        None,
    )
    if duplicate:
        return {"added": 0, "video": duplicate}
    file_id = call("storage", "POST", "/files", content=bytes(content)).json()[
        "file_id"
    ]
    item = save(
        "videos",
        {
            "file_id": file_id,
            "sha256": digest,
            "path": source["filename"],
            "class": source["class"],
            "label": CONFIG["ml"]["classes"].index(source["class"]),
            "group": source["group"],
            "split": source["split"],
            "source": source["url"],
            "dataset": "UCF101 external clip",
        },
    )
    return {"added": 1, "video": item}


@app.post("/collect")
def collect():
    source = Path(CONFIG["collector"]["source"]).resolve()
    manifest = source / "manifest.json"
    if not manifest.exists():
        raise HTTPException(409, "prepare UCF101 first: python scripts/prepare_data.py")
    items = json.loads(manifest.read_text("utf-8"))
    videos = records("videos")
    existing = {v["sha256"] for v in videos}
    added = 0
    for item in items:
        if any(
            v["group"] == item["group"] and v["split"] != item["split"] for v in videos
        ):
            raise HTTPException(409, "source group belongs to another split")
        path = (source / item["path"]).resolve()
        if not path.is_relative_to(source) or not path.is_file():
            raise HTTPException(400, "invalid source path")
        content = path.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        if any(v["sha256"] == digest and v["split"] != item["split"] for v in videos):
            raise HTTPException(409, "source group belongs to another split")
        if digest in existing:
            continue
        uploaded = call("storage", "POST", "/files", content=content).json()
        save("videos", {**item, **uploaded, "sha256": digest})
        existing.add(digest)
        added += 1
    return {"added": added, "total": len(existing)}


@app.get("/batch")
def batch(
    split: str = "train",
    offset: int = Query(0, ge=0),
    limit: int = Query(8, ge=1, le=128),
):
    if split not in {"train", "val", "test"}:
        raise HTTPException(422, "split must be train, val or test")
    values = records("videos", split=split)
    return {
        "items": values[offset : offset + limit],
        "total": len(values),
        "offset": offset,
    }
