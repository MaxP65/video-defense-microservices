import torch
from torch import nn
from torch.nn import functional as F
from torchvision.models import ResNet18_Weights, resnet18


class Classifier(nn.Module):
    def __init__(self, classes, pretrained=False):
        super().__init__()
        backbone = resnet18(
            weights=ResNet18_Weights.IMAGENET1K_V1 if pretrained else None
        )
        self.features = nn.Sequential(*list(backbone.children())[:-1]).requires_grad_(
            False
        )
        self.temporal = nn.Sequential(
            nn.Conv1d(512, 128, 3, padding=1), nn.ReLU(), nn.AdaptiveAvgPool1d(1)
        )
        self.head = nn.Linear(128, classes)
        self.register_buffer(
            "mean", torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
        )
        self.register_buffer(
            "std", torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)
        )
        self.features.eval()

    def train(self, mode=True):
        super().train(mode)
        self.features.eval()
        return self

    def encode(self, x):
        b, c, t, h, w = x.shape
        frames = x.permute(0, 2, 1, 3, 4).reshape(b * t, c, h, w)
        return (
            self.features((frames - self.mean) / self.std)
            .reshape(b, t, 512)
            .transpose(1, 2)
        )

    def classify(self, features):
        return self.head(self.temporal(features).flatten(1))

    def forward(self, x):
        return self.classify(self.encode(x))


class Purifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(3, 32, 3, padding=1),
            nn.ReLU(),
            nn.Conv2d(32, 32, 3, padding=1),
            nn.ReLU(),
            nn.Conv2d(32, 3, 3, padding=1),
        )
        nn.init.zeros_(self.net[-1].weight)
        nn.init.zeros_(self.net[-1].bias)

    def forward(self, x):
        b, c, t, h, w = x.shape
        frames = x.permute(0, 2, 1, 3, 4).reshape(b * t, c, h, w)
        clean = (frames - self.net(frames)).clamp(0, 1)
        return clean.reshape(b, t, c, h, w).permute(0, 2, 1, 3, 4)


def fgsm(model, x, y, epsilon, batch_size=4):
    output = []
    for pixels, labels in zip(x.split(batch_size), y.split(batch_size)):
        pixels = pixels.detach().requires_grad_(True)
        loss = F.cross_entropy(model(pixels), labels)
        (gradient,) = torch.autograd.grad(loss, pixels)
        output.append((pixels + epsilon * gradient.sign()).clamp(0, 1).detach())
    return torch.cat(output)
