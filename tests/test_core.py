import hashlib
import json
import sys
from pathlib import Path

import pytest
import torch
from fastapi.testclient import TestClient
from torch import nn
from torch.nn import functional as F

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ml.models import Classifier, Purifier, fgsm

torch.set_num_threads(2)


def test_fgsm_uses_real_gradient_and_respects_budget():
    torch.manual_seed(7)
    model = Classifier(3).eval()
    x = torch.rand(2, 3, 4, 12, 12) * 0.8 + 0.1
    y = torch.tensor([0, 1])
    epsilon = 1e-3
    attacked = fgsm(model, x, y, epsilon)
    assert not torch.equal(attacked, x)
    assert (attacked - x).abs().max() <= epsilon + 1e-6
    assert attacked.min() >= 0 and attacked.max() <= 1
    assert F.cross_entropy(model(attacked), y) > F.cross_entropy(model(x), y)
    assert torch.equal(fgsm(model, x, y, 0), x)
    assert all(p.grad is None for p in model.parameters())


def test_purifier_identity_and_second_order_classifier_gradient():
    purifier = Purifier()
    classifier = Classifier(3).eval().requires_grad_(False)
    x = torch.rand(1, 3, 4, 12, 12).requires_grad_(True)
    assert torch.equal(purifier(x), x)
    output = nn.Sequential(purifier, classifier)(x)
    (gradient,) = torch.autograd.grad(output.square().sum(), x, create_graph=True)
    (second,) = torch.autograd.grad(gradient.square().sum(), x)
    assert gradient.norm() > 0
    assert torch.isfinite(second).all()


def test_storage_crud_files_and_missing_records(tmp_path, monkeypatch):
    import storage.app as storage

    monkeypatch.setattr(storage, "root", tmp_path)
    with TestClient(storage.app) as client:
        created = client.post("/records/videos", json={"class": "action"}).json()
        item_id = created["id"]
        assert client.get("/records/videos/" + item_id).json()["class"] == "action"
        assert (
            client.put(
                "/records/videos/" + item_id, json={"class": "other"}
            ).status_code
            == 200
        )
        assert client.get("/records/videos").json()[0]["class"] == "other"
        assert client.post("/files", content=b"video").status_code == 201
        file_id = client.post("/files", content=b"weights").json()["file_id"]
        assert client.get("/files/" + file_id).content == b"weights"
        assert client.get("/files/../../config/docker.toml").status_code == 404
        assert client.delete("/records/videos/" + item_id).status_code == 204
        assert client.get("/records/videos/" + item_id).status_code == 404
        assert client.post("/records/unknown", json={}).status_code == 404


def test_real_dataset_has_disjoint_groups_and_files():
    from common import CONFIG

    root = Path(CONFIG["collector"]["source"])
    manifest = root / "manifest.json"
    if not manifest.exists():
        pytest.skip("run prepare_data.py to check real dataset")
    values = json.loads(manifest.read_text("utf-8"))
    groups = {}
    hashes = {}
    for split in ("train", "val", "test"):
        items = [v for v in values if v["split"] == split]
        assert {v["label"] for v in items} == set(range(len(CONFIG["ml"]["classes"])))
        groups[split] = {v["group"] for v in items}
        hashes[split] = {
            hashlib.sha256((root / v["path"]).read_bytes()).hexdigest() for v in items
        }
    for a, b in [("train", "val"), ("train", "test"), ("val", "test")]:
        assert not groups[a] & groups[b]
        assert not hashes[a] & hashes[b]


def test_preview_contains_real_model_resolution():
    import base64
    import cv2
    import numpy as np
    from common import CONFIG
    from ml.video import preview

    clip = torch.rand(
        3, CONFIG["ml"]["frames"], CONFIG["ml"]["height"], CONFIG["ml"]["size"]
    )
    frames = preview(clip)
    assert len(frames) == CONFIG["ml"]["frames"]
    encoded = base64.b64decode(frames[0].split(",", 1)[1])
    decoded = cv2.imdecode(np.frombuffer(encoded, dtype=np.uint8), cv2.IMREAD_COLOR)
    assert decoded.shape == (168, 224, 3)
    expected = (clip[:, 0].permute(1, 2, 0).numpy() * 255).round().astype("uint8")
    assert np.array_equal(cv2.cvtColor(decoded, cv2.COLOR_BGR2RGB), expected)


def test_frozen_backbone_caching_matches_input_path():
    torch.manual_seed(42)
    model = Classifier(10).train()
    x = torch.rand(2, 3, 4, 32, 32)
    with torch.no_grad():
        features = model.encode(x)
    loss = F.cross_entropy(model.classify(features), torch.tensor([0, 1]))
    loss.backward()
    assert all(p.grad is None for p in model.features.parameters())
    assert all(
        p.grad is not None and torch.isfinite(p.grad).all()
        for p in model.temporal.parameters()
    )
    assert torch.allclose(model(x), model.classify(features))
    assert not model.features.training


def test_avi_sampling_uses_decoded_length():
    from common import CONFIG
    from ml.video import read_clip

    root = Path(CONFIG["collector"]["source"])
    names = ["v_Diving_g03_c03.avi", "v_HorseRiding_g15_c01.avi"]
    if not all((root / name).exists() for name in names):
        pytest.skip("prepare the curated UCF101 subset first")
    for name in names:
        clip = read_clip((root / name).read_bytes())
        assert clip.shape == (3, 8, 168, 224)
        assert torch.isfinite(clip).all()
        assert not torch.equal(clip[:, 0], clip[:, -1])
