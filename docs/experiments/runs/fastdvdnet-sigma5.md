# fastdvdnet-sigma5

Сгенерировано из `artifacts/fastdvdnet-sigma5/*-run.json` и `artifacts/fastdvdnet-sigma5/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## purifier-run

```json
{
  "created_at": "2026-12-06T17:39:52.510576+00:00",
  "type": "preparation",
  "model_id": "51d520edb047487f9aa9483454d9b4a8",
  "status": "completed",
  "parameters": {
    "epochs": 0,
    "noise_sigma": 5.0
  },
  "id": "f3837878db7e40eca9869cb9153470bc",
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
  "noise_sigma": 5.0,
  "diagnostics": {
    "decision": "passed",
    "checks": {
      "finite": true,
      "clean_accuracy": true,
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
      "correct": 53,
      "n": 60,
      "accuracy": 0.8833333333333333,
      "mse": 3.94682106464946e-05,
      "psnr_db": 44.0375256258267,
      "motion_error": 4.2133631389636624e-05
    },
    "gaussian_baseline": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9,
      "mse": 0.0003593002368385593,
      "psnr_db": 34.44542496523028,
      "motion_error": 0.000705219378384451
    },
    "gaussian_purified": {
      "correct": 53,
      "n": 60,
      "accuracy": 0.8833333333333333,
      "mse": 5.617224475524078e-05,
      "psnr_db": 42.50478220501019,
      "motion_error": 7.206368924623045e-05
    },
    "repeated_center_ablation": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9,
      "mse": 7.779511967479873e-05,
      "psnr_db": 41.09047646773611,
      "motion_error": 0.00012726549418099845
    },
    "noise_sigma": 5.0,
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
        2.346605106140487e-05,
        0.00015342982078436762,
        0.006803368218243122,
        0.00015032546070870012,
        1.4742539860890247e-05,
        0.0,
        0.0
      ],
      "classifier_input_norm": 480.71832275390625,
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
          "correct": 7,
          "n": 60,
          "accuracy": 0.11666666666666667,
          "mse": 4.696314535976853e-05,
          "psnr_db": 43.282428238846826,
          "motion_error": 4.842210316079824e-05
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
      "correct": 7,
      "n": 60,
      "accuracy": 0.11666666666666667,
      "mse": 4.696314535976853e-05,
      "psnr_db": 43.282428238846826,
      "motion_error": 4.842210316079824e-05
    },
    "primary_epsilon": 0.00784313725490196,
    "temporal_context": "five true neighboring frames from one contiguous 8-frame clip; reflect boundaries; no clean external frames",
    "randomness": "deterministic inference; EOT 1; voting 1",
    "seed": 42
  },
  "weights_file": "83830c56b95041dea9e94f79fb5d908b",
  "weights_sha256": "ea465b9854328ff1689d0f2bb270f907b72d8bcac22654c756f8ce325f6a35d2",
  "seconds": 61.32800000000134,
  "split_counts": {
    "val": 60
  },
  "full_manifest": "artifacts\\fastdvdnet-sigma5\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T17:41:07.757571+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "903228104de64327a9bf9c2c638a5449",
  "purifier_id": "51d520edb047487f9aa9483454d9b4a8",
  "epsilon": 0.03137254901960784,
  "adaptive": false,
  "split": "val",
  "true_class": "BasketballDunk",
  "video_name": "v_BasketballDunk_g05_c01.avi",
  "n": 1,
  "sampling": "contiguous",
  "noise_sigma": 5.0,
  "purifier_architecture": "fastdvdnet",
  "resolution": [
    224,
    168
  ],
  "protocol": "classifier-only FGSM; technical demo",
  "admission": "passed",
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
    "confidence": 0.2709611654281616,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9992204904556274,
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
    "mse": 0.00045107118785381317,
    "psnr_db": 33.457549125514234,
    "motion_error": 0.0005314501468092203
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 12.202999999994063,
  "classifier_weights_sha256": "b63a6c7450f067883fa07990376693cc908035710773992d0b50de9a09469f8b",
  "purifier_weights_sha256": "ea465b9854328ff1689d0f2bb270f907b72d8bcac22654c756f8ce325f6a35d2",
  "attack_success": false,
  "restored": false,
  "previews_file": "b1f2770dca694b679d59cac57aa9c878",
  "id": "b4aaf2771f184f5791379c3d80dc2eaf"
}
```
