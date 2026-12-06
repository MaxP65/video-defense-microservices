import io
import hashlib
from pathlib import Path

import httpx
import torch
from torch import nn
from torch.nn import functional as F

from ml.vendor.fastdvdnet import FastDVDnet


REVISION = "c8fdf6182a0340e89dd18f5df25b47337cbede6f"
WEIGHTS_URL = f"https://raw.githubusercontent.com/m-tassano/fastdvdnet/{REVISION}/model_clipped_noise.pth"
WEIGHTS_SHA256 = "8118974ac7defaa5037f73caf87e0cb53efcfa49ae77d55c05ab187f59e55949"


class VideoPurifier(nn.Module):
    def __init__(self, sigma=10, temporal=True):
        super().__init__()
        self.network = FastDVDnet()
        self.sigma = sigma
        self.temporal = temporal
        self.network.requires_grad_(False).eval()

    def train(self, mode=True):
        super().train(mode)
        self.network.eval()
        return self

    def pretrained(self):
        path = Path("data/pretrained/fastdvdnet-clipped.pth")
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            response = httpx.get(WEIGHTS_URL, follow_redirects=True, timeout=120)
            response.raise_for_status()
            if hashlib.sha256(response.content).hexdigest() != WEIGHTS_SHA256:
                raise ValueError("FastDVDnet checkpoint checksum mismatch")
            path.write_bytes(response.content)
        content = path.read_bytes()
        if hashlib.sha256(content).hexdigest() != WEIGHTS_SHA256:
            raise ValueError("FastDVDnet checkpoint checksum mismatch")
        weights = torch.load(io.BytesIO(content), map_location="cpu", weights_only=True)
        self.network.load_state_dict(
            {k.removeprefix("module."): v for k, v in weights.items()}
        )
        return self

    def forward(self, x):
        b, c, t, h, w = x.shape
        centers = torch.arange(t, device=x.device)[:, None]
        if self.temporal and t > 1:
            indices = (centers + torch.arange(-2, 3, device=x.device)) % (2 * t - 2)
            indices = torch.where(indices >= t, 2 * t - 2 - indices, indices)
        else:
            indices = centers.expand(t, 5)
        windows = x[:, :, indices].permute(0, 2, 3, 1, 4, 5).reshape(b * t, 15, h, w)
        windows = F.pad(windows, (0, (-w) % 4, 0, (-h) % 4), mode="reflect")
        noise = windows.new_full(
            (1, 1, windows.shape[-2], windows.shape[-1]), self.sigma / 255
        )
        result = torch.cat(
            [self.network(window, noise).clamp(0, 1) for window in windows.split(1)]
        )
        return result[:, :, :h, :w].reshape(b, t, c, h, w).permute(0, 2, 1, 3, 4)
