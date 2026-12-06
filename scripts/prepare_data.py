import hashlib
import io
import json
import random
import re
import sys
import zipfile
import zlib
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import CONFIG


class RemoteZip(io.RawIOBase):
    def __init__(self, client):
        self.client = client
        self.position = 0
        self.size = CONFIG["dataset"]["archive_bytes"]
        self.start = 0
        self.cache = b""

    def seek(self, offset, whence=0):
        self.position = offset + (
            self.position if whence == 1 else self.size if whence == 2 else 0
        )
        return self.position

    def tell(self):
        return self.position

    def read(self, size=-1):
        size = min(self.size - self.position, size if size >= 0 else self.size)
        if size <= 0:
            return b""
        if not (
            self.start <= self.position
            and self.position + size <= self.start + len(self.cache)
        ):
            end = min(self.size - 1, self.position + max(size, 524288) - 1)
            with self.client.stream(
                "GET",
                CONFIG["dataset"]["url"],
                headers={"Range": f"bytes={self.position}-{end}"},
            ) as response:
                response.raise_for_status()
                expected = f"bytes {self.position}-{end}/{self.size}"
                if (
                    response.status_code != 206
                    or response.headers.get("content-range") != expected
                ):
                    raise ValueError("source does not support verified byte ranges")
                content = response.read()
                if len(content) != end - self.position + 1:
                    raise ValueError("incomplete archive range")
            self.start, self.cache = self.position, content
        offset = self.position - self.start
        self.position += size
        return self.cache[offset : offset + size]


def prepare():
    root = Path(CONFIG["collector"]["source"])
    root.mkdir(parents=True, exist_ok=True)
    result = []
    with (
        httpx.Client(follow_redirects=True, timeout=120) as client,
        zipfile.ZipFile(RemoteZip(client)) as archive,
    ):
        for label, action in enumerate(CONFIG["ml"]["classes"]):
            grouped = {}
            for member in sorted(archive.infolist(), key=lambda v: v.filename):
                match = re.fullmatch(
                    r"v_" + re.escape(action) + r"_(g\d+)_c\d+\.avi",
                    Path(member.filename).name,
                )
                if match:
                    grouped.setdefault(match[1], []).append(member)
            groups = sorted(grouped)
            random.Random(CONFIG["ml"]["seed"]).shuffle(groups)
            if len(groups) < 5:
                raise ValueError(f"not enough independent groups for {action}")
            first, second = int(len(groups) * 0.6), int(len(groups) * 0.8)
            splits = {
                "train": groups[:first],
                "val": groups[first:second],
                "test": groups[second:],
            }
            for split, selected in splits.items():
                candidates = [m for group in selected for m in grouped[group]]
                random.Random(CONFIG["ml"]["seed"]).shuffle(candidates)
                limit = CONFIG["dataset"][split + "_per_class"]
                if len(candidates) < limit:
                    raise ValueError(f"not enough clips for {action}/{split}")
                for member in candidates[:limit]:
                    name = Path(member.filename).name
                    path = root / name
                    if not path.exists():
                        path.write_bytes(archive.read(member))
                    content = path.read_bytes()
                    if (
                        len(content) != member.file_size
                        or zlib.crc32(content) != member.CRC
                    ):
                        raise ValueError(f"clip checksum mismatch: {name}")
                    result.append(
                        {
                            "path": name,
                            "class": action,
                            "label": label,
                            "split": split,
                            "group": action
                            + "_"
                            + re.search(r"_g\d+_", name)[0].strip("_"),
                            "source": CONFIG["dataset"]["url"] + "#" + member.filename,
                            "dataset": "UCF101 curated 10",
                            "sha256": hashlib.sha256(content).hexdigest(),
                            "archive_sha256": CONFIG["dataset"]["archive_sha256"],
                            "archive_member": member.filename,
                        }
                    )
            print(action, sum(v["class"] == action for v in result), flush=True)
    (root / "manifest.json").write_text(json.dumps(result, indent=2), "utf-8")
    print(
        json.dumps(
            {s: sum(v["split"] == s for v in result) for s in ("train", "val", "test")}
        )
    )


if __name__ == "__main__":
    prepare()
