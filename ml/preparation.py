import hashlib
import io
import time

import torch

from common import CONFIG, call, records, save
from ml.denoiser import REVISION, WEIGHTS_SHA256, WEIGHTS_URL, VideoPurifier
from ml.models import fgsm
from ml.video import dataset


def prepare(run, record, classifier_record):
    from ml.training import fingerprint, load_model, metrics

    started = time.monotonic()
    try:
        settings = CONFIG["ml"]
        torch.manual_seed(settings["seed"])
        torch.set_num_threads(settings["threads"])
        device = (
            "cuda"
            if torch.cuda.is_available() and settings["device"] in {"auto", "cuda"}
            else "cpu"
        )
        run.update(
            status="running",
            stage="loading pretrained weights",
            code_sha256=fingerprint(),
            config=settings,
            optimizer_steps=0,
            weights_origin={
                "url": WEIGHTS_URL,
                "sha256": WEIGHTS_SHA256,
                "revision": REVISION,
            },
            protocol="frozen pretrained FastDVDnet diagnostics; contiguous frames; validation only; not robustness evaluation",
            classifier_id=classifier_record["id"],
            classifier_weights_sha256=classifier_record["weights_sha256"],
        )
        save("runs", run, run["id"])
        sigma = run["parameters"]["noise_sigma"]
        model = VideoPurifier(sigma).pretrained().to(device).eval()
        classifier = load_model(classifier_record, device).eval().requires_grad_(False)
        items = records("videos", split="val")
        training_items = records("videos", split="train")
        if {v["group"] for v in items} & {v["group"] for v in training_items}:
            raise ValueError("train/val leakage")
        x, y = dataset(items, device, "contiguous")
        run.update(
            stage="validation diagnostics",
            splits={"val": items},
            sampling="contiguous",
            noise_sigma=sigma,
        )
        save("runs", run, run["id"])
        noisy = (x + torch.randn_like(x) * sigma / 255).clamp(0, 1)
        clean = metrics(classifier, x, y)
        clean_purified = metrics(classifier, x, y, model, x)
        before = metrics(classifier, noisy, y, reference=x)
        after = metrics(classifier, noisy, y, model, x)
        repeated = VideoPurifier(sigma, temporal=False).to(device).eval()
        repeated.load_state_dict(model.state_dict())
        no_context = metrics(classifier, noisy, y, repeated, x)
        top, left = (x.shape[-2] - 64) // 2, (x.shape[-1] - 64) // 2
        probe = (
            x[:1, :, :, top : top + 64, left : left + 64].detach().requires_grad_(True)
        )
        output = model(probe)
        temporal_gradient = torch.autograd.grad(output[:, :, 3].square().mean(), probe)[
            0
        ]
        temporal_norms = [
            float(temporal_gradient[:, :, i].norm()) for i in range(probe.shape[2])
        ]
        score = classifier(model(probe)).square().sum()
        gradient = torch.autograd.grad(score, probe, create_graph=True)[0]
        second = torch.autograd.grad(gradient.square().sum(), probe)[0]
        checks = {
            "finite": all(
                torch.isfinite(p).all().item() for p in model.state_dict().values()
            ),
            "clean_accuracy": clean_purified["correct"] >= clean["correct"] - 1,
            "clean_quality": clean_purified["psnr_db"] >= 35,
            "gaussian_restoration": after["mse"] < before["mse"] * 0.99,
            "motion_preserved": after["motion_error"] < before["motion_error"],
            "temporal_effect": after["mse"] < no_context["mse"],
            "neighbor_gradients": all(temporal_norms[i] > 0 for i in (1, 2, 4, 5)),
            "input_gradient": bool(torch.isfinite(gradient).all())
            and float(gradient.norm()) > 0,
            "second_order": bool(torch.isfinite(second).all()),
            "frozen": all(not p.requires_grad for p in model.parameters()),
        }
        attacked = fgsm(classifier, x, y, 2 / 255, batch_size=1)
        attack_before = metrics(classifier, attacked, y, reference=x)
        attack_after = metrics(classifier, attacked, y, model, x)
        diagnosis = {
            "decision": "passed" if all(checks.values()) else "inconclusive",
            "checks": checks,
            "mode": "pretrained frozen model; no training or optimizer steps",
            "loss": "external pretrained denoising; validation MSE only",
            "clean": clean,
            "clean_purified": clean_purified,
            "gaussian_baseline": before,
            "gaussian_purified": after,
            "repeated_center_ablation": no_context,
            "noise_sigma": sigma,
            "gradient_probe": {
                "n": 1,
                "frames": 8,
                "size": [64, 64],
                "source": "validation crop",
                "target_frame": 3,
                "temporal_input_norms": temporal_norms,
                "classifier_input_norm": float(gradient.norm()),
                "second_order_finite": bool(torch.isfinite(second).all()),
            },
            "ordinary_fgsm": {"2": {"baseline": attack_before, "full": attack_after}},
            "attacked_baseline": attack_before,
            "purified": attack_after,
            "primary_epsilon": 2 / 255,
            "temporal_context": "five true neighboring frames from one contiguous 8-frame clip; reflect boundaries; no clean external frames",
            "randomness": "deterministic inference; EOT 1; voting 1",
            "seed": settings["seed"],
        }
        buffer = io.BytesIO()
        torch.save(model.state_dict(), buffer)
        content = buffer.getvalue()
        file_id = call("storage", "POST", "/files", content=content).json()["file_id"]
        record.update(
            status="trained",
            classifier_id=classifier_record["id"],
            noise_sigma=sigma,
            weights_file=file_id,
            weights_sha256=hashlib.sha256(content).hexdigest(),
            weights_origin="official pretrained FastDVDnet",
            run_id=run["id"],
            parameters=sum(p.numel() for p in model.parameters()),
            diagnostics=diagnosis,
        )
        save("models", record, record["id"])
        run.update(
            status="completed",
            diagnostics=diagnosis,
            weights_file=file_id,
            weights_sha256=record["weights_sha256"],
            seconds=time.monotonic() - started,
        )
        save("runs", run, run["id"])
    except Exception as error:
        run.update(
            status="failed", error=str(error), seconds=time.monotonic() - started
        )
        save("runs", run, run["id"])
        save("models", {**record, "status": "failed"}, record["id"])
