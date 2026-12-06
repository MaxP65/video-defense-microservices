# fastdvdnet-sigma15

Сгенерировано из `artifacts/fastdvdnet-sigma15/*-run.json` и `artifacts/fastdvdnet-sigma15/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## purifier-run

```json
{
  "created_at": "2026-12-06T17:41:09.559228+00:00",
  "type": "preparation",
  "model_id": "7fa2ecd479454dd6bd5c3a2939bd6e8e",
  "status": "completed",
  "parameters": {
    "epochs": 0,
    "noise_sigma": 15.0
  },
  "id": "80f2882881144d6795c35eb0235048f4",
  "stage": "validation diagnostics",
  "code_sha256": "14e34c3276660ff25cf28d66d69be52e7ca08415cd1c60f4f1cd74ce10b76a6c",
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
  "noise_sigma": 15.0,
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
      "mse": 0.00015193944321557258,
      "psnr_db": 38.18329469407629,
      "motion_error": 0.00016562439911164498
    },
    "gaussian_baseline": {
      "correct": 51,
      "n": 60,
      "accuracy": 0.85,
      "mse": 0.0031286336947232486,
      "psnr_db": 25.046452817476844,
      "motion_error": 0.006116619240492583
    },
    "gaussian_purified": {
      "correct": 51,
      "n": 60,
      "accuracy": 0.85,
      "mse": 0.0001787972748085546,
      "psnr_db": 37.476391049172065,
      "motion_error": 0.0002176925969251897
    },
    "repeated_center_ablation": {
      "correct": 53,
      "n": 60,
      "accuracy": 0.8833333333333333,
      "mse": 0.0005231047767059256,
      "psnr_db": 32.81411314215436,
      "motion_error": 0.000994290830567479
    },
    "noise_sigma": 15.0,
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
        8.255510329036042e-05,
        0.0008970556664280593,
        0.00552787072956562,
        0.0009154733270406723,
        7.263229053933173e-05,
        0.0,
        0.0
      ],
      "classifier_input_norm": 391.576904296875,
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
          "correct": 30,
          "n": 60,
          "accuracy": 0.5,
          "mse": 0.00015311072493204848,
          "psnr_db": 38.149943872529334,
          "motion_error": 0.00016619099963766833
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
      "correct": 30,
      "n": 60,
      "accuracy": 0.5,
      "mse": 0.00015311072493204848,
      "psnr_db": 38.149943872529334,
      "motion_error": 0.00016619099963766833
    },
    "primary_epsilon": 0.00784313725490196,
    "temporal_context": "five true neighboring frames from one contiguous 8-frame clip; reflect boundaries; no clean external frames",
    "randomness": "deterministic inference; EOT 1; voting 1",
    "seed": 42
  },
  "weights_file": "39af6d765fa142cfaf80333be82f0b56",
  "weights_sha256": "ea465b9854328ff1689d0f2bb270f907b72d8bcac22654c756f8ce325f6a35d2",
  "seconds": 60.17199999999866,
  "split_counts": {
    "val": 60
  },
  "full_manifest": "artifacts\\fastdvdnet-sigma15\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T17:42:23.260019+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "903228104de64327a9bf9c2c638a5449",
  "purifier_id": "7fa2ecd479454dd6bd5c3a2939bd6e8e",
  "epsilon": 0.03137254901960784,
  "adaptive": false,
  "split": "val",
  "true_class": "BasketballDunk",
  "video_name": "v_BasketballDunk_g05_c01.avi",
  "n": 1,
  "sampling": "contiguous",
  "noise_sigma": 15.0,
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
    "class": "Diving",
    "confidence": 0.2907249629497528,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9993171691894531,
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
    "mse": 0.00032914665644057095,
    "psnr_db": 34.826105522285495,
    "motion_error": 0.00036687194369733334
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 12.51600000000326,
  "classifier_weights_sha256": "b63a6c7450f067883fa07990376693cc908035710773992d0b50de9a09469f8b",
  "purifier_weights_sha256": "ea465b9854328ff1689d0f2bb270f907b72d8bcac22654c756f8ce325f6a35d2",
  "attack_success": false,
  "restored": false,
  "previews_file": "52d6bf67c22a4073b05605740f5cd7af",
  "id": "bea8a549e77443919b6e6edcb7fe168d"
}
```
