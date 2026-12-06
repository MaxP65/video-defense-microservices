import base64
import tempfile
from pathlib import Path

import cv2
import numpy as np
import torch

from common import CONFIG, call


def read_clip(content, sampling="uniform"):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "video.avi"
        path.write_bytes(content)
        capture = cv2.VideoCapture(str(path))
        decoded = []
        try:
            while True:
                ok, frame = capture.read()
                if not ok:
                    break
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                decoded.append(
                    cv2.resize(
                        frame,
                        (CONFIG["ml"]["size"], CONFIG["ml"]["height"]),
                        interpolation=cv2.INTER_AREA,
                    )
                )
        finally:
            capture.release()
        if len(decoded) < CONFIG["ml"]["frames"]:
            raise ValueError("video contains too few decodable frames")
        if sampling == "contiguous":
            start = (len(decoded) - CONFIG["ml"]["frames"]) // 2
            indices = range(start, start + CONFIG["ml"]["frames"])
        else:
            indices = np.linspace(0, len(decoded) - 1, CONFIG["ml"]["frames"]).astype(
                int
            )
        frames = [decoded[i] for i in indices]
    return torch.from_numpy(np.stack(frames)).permute(3, 0, 1, 2).float() / 255


def dataset(items, device, sampling="uniform"):
    clips = [
        read_clip(call("storage", "GET", "/files/" + v["file_id"]).content, sampling)
        for v in items
    ]
    return torch.stack(clips).to(device), torch.tensor(
        [v["label"] for v in items], device=device
    )


def preview(clip):
    frames = (
        (clip.detach().cpu().permute(1, 2, 3, 0).numpy() * 255)
        .round()
        .clip(0, 255)
        .astype("uint8")
    )
    result = []
    for frame in frames:
        ok, encoded = cv2.imencode(".png", cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))
        if not ok:
            raise ValueError("cannot encode frame")
        result.append("data:image/png;base64," + base64.b64encode(encoded).decode())
    return result
