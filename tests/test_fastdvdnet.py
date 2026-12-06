import torch
from torch import nn

from ml.denoiser import VideoPurifier


torch.set_num_threads(2)


class WindowMean(nn.Module):
    def forward(self, windows, noise):
        n, _, h, w = windows.shape
        return windows.reshape(n, 5, 3, h, w).mean(1)


def test_temporal_neighbors_and_reflect_boundaries_keep_input_gradients():
    model = VideoPurifier(10)
    model.network = WindowMean()
    model.train()
    assert not model.network.training
    x = (
        torch.arange(8)
        .float()
        .view(1, 1, 8, 1, 1)
        .expand(1, 3, 8, 13, 15)
        .clone()
        .div(10)
        .requires_grad_(True)
    )
    output = model(x)
    assert output.shape == x.shape
    assert torch.allclose(output[:, :, 0], torch.full_like(output[:, :, 0], 0.12))
    gradient = torch.autograd.grad(output[:, :, 3].sum(), x)[0]
    assert all(gradient[:, :, i].norm() > 0 for i in (1, 2, 3, 4, 5))
    assert all(gradient[:, :, i].norm() == 0 for i in (0, 6, 7))
    model.temporal = False
    assert torch.allclose(model(x), x)


def test_wrapper_matches_official_network_for_an_interior_window():
    torch.manual_seed(42)
    model = VideoPurifier(10).eval()
    pixels = torch.rand(1, 3, 5, 16, 16)
    window = pixels.permute(0, 2, 1, 3, 4).reshape(1, 15, 16, 16)
    with torch.no_grad():
        reference = model.network(window, torch.full((1, 1, 16, 16), 10 / 255)).clamp(
            0, 1
        )
        actual = model(pixels)[:, :, 2]
    assert torch.equal(actual, reference)
    assert all(not p.requires_grad for p in model.parameters())
