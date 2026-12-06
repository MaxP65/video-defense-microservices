# fastdvdnet-sigma8

Сгенерировано из `artifacts/fastdvdnet-sigma8/*-run.json` и `artifacts/fastdvdnet-sigma8/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## purifier-run

```json
{
  "created_at": "2026-12-06T17:44:01.542998+00:00",
  "type": "preparation",
  "model_id": "61cf2315db824c7d89b74d0f23dcc04a",
  "status": "completed",
  "parameters": {
    "epochs": 0,
    "noise_sigma": 8.0
  },
  "id": "2d1ec3be12e94b8eac26cd477e02410c",
  "stage": "validation diagnostics",
  "code_sha256": "5b9b84e6c7154a36afc9c8c7c53b955d7fdbad8e33b3c821aa1c9f20b5e85336",
  "config": {
    "classes": [
      "BasketballDunk",
      "Biking",
      "Diving",
      "HorseRiding",
      "PlayingGuitar",
      "PlayingPiano",
      "SkateBoarding",
      "Skiing",
      "Surfing",
      "BrushingTeeth"
    ],
    "frames": 8,
    "sampling": "contiguous",
    "noise_sigma": 10,
    "size": 224,
    "height": 168,
    "epochs": 40,
    "batch_size": 4,
    "learning_rate": 0.001,
    "epsilon": 0.03137254901960784,
    "seed": 42,
    "device": "auto",
    "threads": 2,
    "min_classifier_accuracy": 0.5,
    "min_mse_improvement": 0.01
  },
  "optimizer_steps": 0,
  "weights_origin": {
    "url": "https://raw.githubusercontent.com/m-tassano/fastdvdnet/c8fdf6182a0340e89dd18f5df25b47337cbede6f/model_clipped_noise.pth",
    "sha256": "8118974ac7defaa5037f73caf87e0cb53efcfa49ae77d55c05ab187f59e55949",
    "revision": "c8fdf6182a0340e89dd18f5df25b47337cbede6f"
  },
  "protocol": "frozen pretrained FastDVDnet diagnostics; contiguous frames; validation only; not robustness evaluation",
  "classifier_id": "903228104de64327a9bf9c2c638a5449",
  "classifier_weights_sha256": "b63a6c7450f067883fa07990376693cc908035710773992d0b50de9a09469f8b",
  "sampling": "contiguous",
  "noise_sigma": 8.0,
  "diagnostics": {
    "decision": "inconclusive",
    "checks": {
      "finite": true,
      "clean_accuracy": false,
      "clean_quality": true,
      "gaussian_restoration": true,
      "motion_preserved": true,
      "temporal_effect": true,
      "neighbor_gradients": true,
      "input_gradient": true,
      "second_order": true,
      "frozen": true
    },
    "mode": "pretrained frozen model; no training or optimizer steps",
    "loss": "external pretrained denoising; validation MSE only",
    "clean": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9
    },
    "clean_purified": {
      "correct": 52,
      "n": 60,
      "accuracy": 0.8666666666666667,
      "mse": 6.753667403245345e-05,
      "psnr_db": 41.704603308033484,
      "motion_error": 7.551017285247023e-05
    },
    "gaussian_baseline": {
      "correct": 52,
      "n": 60,
      "accuracy": 0.8666666666666667,
      "mse": 0.0009119061209882299,
      "psnr_db": 30.400498691664982,
      "motion_error": 0.0017877433371419709
    },
    "gaussian_purified": {
      "correct": 52,
      "n": 60,
      "accuracy": 0.8666666666666667,
      "mse": 8.920786834399526e-05,
      "psnr_db": 40.49596838138755,
      "motion_error": 0.00011455576398778551
    },
    "repeated_center_ablation": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9,
      "mse": 0.00017873379401862622,
      "psnr_db": 37.477933256799105,
      "motion_error": 0.00032468038455893595
    },
    "noise_sigma": 8.0,
    "gradient_probe": {
      "n": 1,
      "frames": 8,
      "size": [
        64,
        64
      ],
      "source": "validation crop",
      "target_frame": 3,
      "temporal_input_norms": [
        0.0,
        3.354906220920384e-05,
        0.00030728033743798733,
        0.006585333961993456,
        0.0003093239211011678,
        2.338120793865528e-05,
        0.0,
        0.0
      ],
      "classifier_input_norm": 436.4713134765625,
      "second_order_finite": true
    },
    "ordinary_fgsm": {
      "2": {
        "baseline": {
          "correct": 3,
          "n": 60,
          "accuracy": 0.05,
          "mse": 5.81516290064125e-05,
          "psnr_db": 42.3543811483774,
          "motion_error": 7.837984934061145e-05
        },
        "full": {
          "correct": 15,
          "n": 60,
          "accuracy": 0.25,
          "mse": 7.098678640128734e-05,
          "psnr_db": 41.488224840565515,
          "motion_error": 7.797341016460754e-05
        }
      }
    },
    "attacked_baseline": {
      "correct": 3,
      "n": 60,
      "accuracy": 0.05,
      "mse": 5.81516290064125e-05,
      "psnr_db": 42.3543811483774,
      "motion_error": 7.837984934061145e-05
    },
    "purified": {
      "correct": 15,
      "n": 60,
      "accuracy": 0.25,
      "mse": 7.098678640128734e-05,
      "psnr_db": 41.488224840565515,
      "motion_error": 7.797341016460754e-05
    },
    "primary_epsilon": 0.00784313725490196,
    "temporal_context": "five true neighboring frames from one contiguous 8-frame clip; reflect boundaries; no clean external frames",
    "randomness": "deterministic inference; EOT 1; voting 1",
    "seed": 42
  },
  "weights_file": "f912b40f73844d8aa856ad2a91dd243e",
  "weights_sha256": "ea465b9854328ff1689d0f2bb270f907b72d8bcac22654c756f8ce325f6a35d2",
  "seconds": 62.5,
  "split_counts": {
    "val": 60
  },
  "full_manifest": "artifacts\\fastdvdnet-sigma8\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T17:45:17.728774+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "903228104de64327a9bf9c2c638a5449",
  "purifier_id": "61cf2315db824c7d89b74d0f23dcc04a",
  "epsilon": 0.03137254901960784,
  "adaptive": false,
  "split": "val",
  "true_class": "BasketballDunk",
  "video_name": "v_BasketballDunk_g05_c01.avi",
  "n": 1,
  "sampling": "contiguous",
  "noise_sigma": 8.0,
  "purifier_architecture": "fastdvdnet",
  "resolution": [
    224,
    168
  ],
  "protocol": "classifier-only FGSM; technical demo",
  "admission": "inconclusive",
  "clean": {
    "class": "BasketballDunk",
    "confidence": 0.9992063641548157,
    "correct": true
  },
  "attacked": {
    "class": "BasketballDunk",
    "confidence": 0.2500235438346863,
    "correct": true
  },
  "purified": {
    "class": "PlayingPiano",
    "confidence": 0.30605950951576233,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9993997812271118,
    "correct": true
  },
  "attacked_quality": {
    "correct": 1,
    "n": 1,
    "accuracy": 1.0,
    "mse": 0.0008640725864097476,
    "psnr_db": 30.63449773084653,
    "motion_error": 0.001320999930612743
  },
  "purified_quality": {
    "correct": 0,
    "n": 1,
    "accuracy": 0.0,
    "mse": 0.0003462345339357853,
    "psnr_db": 34.60629617137202,
    "motion_error": 0.0003691821766551584
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 12.343000000000757,
  "classifier_weights_sha256": "b63a6c7450f067883fa07990376693cc908035710773992d0b50de9a09469f8b",
  "purifier_weights_sha256": "ea465b9854328ff1689d0f2bb270f907b72d8bcac22654c756f8ce325f6a35d2",
  "attack_success": false,
  "restored": false,
  "previews_file": "ad5deddced7e4b3ea388f0252a74bd42",
  "id": "88eb3ced63484e67a227b8745f9dd9c0"
}
```
