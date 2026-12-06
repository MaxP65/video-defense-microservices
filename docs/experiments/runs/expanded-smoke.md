# Smoke после исправления AVI

Сгенерировано из `artifacts/expanded-smoke-fixed/*-run.json` и `artifacts/expanded-smoke-fixed/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## classifier-run

```json
{
  "created_at": "2026-12-06T15:59:41.254486+00:00",
  "type": "training",
  "model_id": "a86751373a27465281efe2436b6248be",
  "status": "completed",
  "parameters": {
    "epochs": 1
  },
  "id": "41a851ff47eb4f4abab5bf3f2aa7b986",
  "pretrained_weights": {
    "url": "https://download.pytorch.org/models/resnet18-f37072fd.pth",
    "sha256": "f37072fd47e89c5e827621c5baffa7500819f7896bbacec160b1a16c560e07ec"
  },
  "code_sha256": "e7ffe3c6d9bc880da5deb2d87aef27df3bf7f5d0097a15817a1d3207b3d88f20",
  "device": "cuda",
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
    "size": 224,
    "height": 168,
    "epochs": 1,
    "batch_size": 4,
    "learning_rate": 0.001,
    "epsilon": 0.03137254901960784,
    "seed": 42,
    "device": "auto",
    "threads": 2,
    "min_classifier_accuracy": 0.5,
    "min_mse_improvement": 0.01
  },
  "model_architecture": "resnet18-temporal",
  "initialization": "ImageNet1K V1; frozen ResNet18",
  "environment": {
    "torch": "2.4.1+cu121",
    "cuda": "12.1"
  },
  "attack": {
    "method": "untargeted FGSM",
    "epsilon": 0.03137254901960784,
    "iterations": 1,
    "eot": 1,
    "voting": 1
  },
  "protocol": "training diagnostics; validation only; not a robustness evaluation",
  "epoch": 1,
  "diagnostics": {
    "initial_val_loss": 2.2383392651875815,
    "best_val_loss": 1.273725163936615,
    "initial_train_loss": 2.2734039465586346,
    "all_finite": true,
    "gradient_norms": {
      "temporal.0.weight": 4.507576942443848,
      "temporal.0.bias": 0.10702778398990631,
      "head.weight": 6.446092128753662,
      "head.bias": 0.33491456508636475
    },
    "loss": "cross_entropy",
    "loss_weight": 1.0,
    "temporal_loss": "not used",
    "seed": 42,
    "validation": {
      "correct": 40,
      "n": 60,
      "accuracy": 0.6666666666666666
    },
    "reversed_time": {
      "correct": 40,
      "n": 60,
      "accuracy": 0.6666666666666666
    },
    "repeated_frame": {
      "correct": 40,
      "n": 60,
      "accuracy": 0.6666666666666666
    },
    "decision": "passed"
  },
  "weights_file": "6b58423c169b46299b69f768fd37ccfc",
  "weights_sha256": "c07dfd188300d6d5689b9f24c228ab0de70aacf842dfee2f512e05ad0df8ba80",
  "seconds": 52.25,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\expanded-smoke-fixed\\classifier-run.json"
}
```

## purifier-run

```json
{
  "created_at": "2026-12-06T16:00:33.971901+00:00",
  "type": "training",
  "model_id": "c7d1a2e2e8634ebbb7a56b3aa64fc99d",
  "status": "completed",
  "parameters": {
    "epochs": 1
  },
  "id": "1bd9f330e32e4d68a1fef42489dacce8",
  "code_sha256": "e7ffe3c6d9bc880da5deb2d87aef27df3bf7f5d0097a15817a1d3207b3d88f20",
  "device": "cuda",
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
    "size": 224,
    "height": 168,
    "epochs": 1,
    "batch_size": 4,
    "learning_rate": 0.001,
    "epsilon": 0.03137254901960784,
    "seed": 42,
    "device": "auto",
    "threads": 2,
    "min_classifier_accuracy": 0.5,
    "min_mse_improvement": 0.01
  },
  "model_architecture": "residual32",
  "initialization": "seeded residual; identity output",
  "environment": {
    "torch": "2.4.1+cu121",
    "cuda": "12.1"
  },
  "attack": {
    "method": "untargeted FGSM",
    "epsilon": 0.03137254901960784,
    "iterations": 1,
    "eot": 1,
    "voting": 1
  },
  "protocol": "training diagnostics; validation only; not a robustness evaluation",
  "classifier_id": "a86751373a27465281efe2436b6248be",
  "classifier_weights_sha256": "c07dfd188300d6d5689b9f24c228ab0de70aacf842dfee2f512e05ad0df8ba80",
  "epoch": 1,
  "diagnostics": {
    "initial_val_loss": 0.0009208406748560568,
    "best_val_loss": 0.000851429703955849,
    "initial_train_loss": 0.000913623656379059,
    "all_finite": true,
    "gradient_norms": {
      "net.0.weight": 6.736817886121571e-05,
      "net.0.bias": 0.00010050029231933877,
      "net.2.weight": 0.0001955742627615109,
      "net.2.bias": 9.270229929825291e-05,
      "net.4.weight": 0.0004582482506521046,
      "net.4.bias": 0.0009950369130820036
    },
    "loss": "MSE",
    "loss_weight": 1.0,
    "temporal_loss": "not used",
    "seed": 42,
    "clean": {
      "correct": 40,
      "n": 60,
      "accuracy": 0.6666666666666666
    },
    "attacked_baseline": {
      "correct": 4,
      "n": 60,
      "accuracy": 0.06666666666666667,
      "mse": 0.0009208406787365675,
      "psnr_db": 30.35815503712973,
      "motion_error": 0.001724973910798629
    },
    "purified": {
      "correct": 4,
      "n": 60,
      "accuracy": 0.06666666666666667,
      "mse": 0.000851429703955849,
      "psnr_db": 30.698512025978225,
      "motion_error": 0.0016300887335091829
    },
    "clean_purified": {
      "correct": 40,
      "n": 60,
      "accuracy": 0.6666666666666666,
      "mse": 1.4657733724258529e-05,
      "psnr_db": 48.339331720640935,
      "motion_error": 6.095938791380225e-06
    },
    "zero_loss_ablation": {
      "result": {
        "correct": 4,
        "n": 60,
        "accuracy": 0.06666666666666667,
        "mse": 0.0009208406748560568,
        "psnr_db": 30.35815505543131,
        "motion_error": 0.0017249739030376077
      },
      "steps": 30,
      "epochs": 1,
      "seed": 42,
      "loss_weight": 0.0,
      "weighted_loss": 0.0,
      "gradient_norm": 0.0,
      "reason": "same initialization, batches and optimizer budget; MSE weight zero"
    },
    "temporal_context": "framewise purifier; no neighboring-frame input",
    "randomness": "deterministic inference; no random routes or voting",
    "classifier_input_gradient_norm": 9.764042854309082,
    "classifier_second_derivative_finite": true,
    "validation_gradient_norms": {
      "net.0.weight": 9.694078471511602e-05,
      "net.0.bias": 4.0694565541343763e-05,
      "net.2.weight": 0.0002307927788933739,
      "net.2.bias": 8.389756840188056e-05,
      "net.4.weight": 0.000603074673563242,
      "net.4.bias": 0.0013402275508269668
    },
    "decision": "passed"
  },
  "weights_file": "289a72d810d24ec1a2477d513c53e1c2",
  "weights_sha256": "cd1c603e9ef423d2d4be9fc40790a1abab910945e81c3fe3d894c5cf286d761e",
  "seconds": 56.25,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\expanded-smoke-fixed\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T16:01:36.612949+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "a86751373a27465281efe2436b6248be",
  "purifier_id": "c7d1a2e2e8634ebbb7a56b3aa64fc99d",
  "epsilon": 0.03137254901960784,
  "adaptive": false,
  "split": "val",
  "true_class": "BasketballDunk",
  "video_name": "v_BasketballDunk_g05_c01.avi",
  "n": 1,
  "resolution": [
    224,
    168
  ],
  "protocol": "classifier-only FGSM; technical demo",
  "admission": "passed",
  "clean": {
    "class": "BasketballDunk",
    "confidence": 0.4469124674797058,
    "correct": true
  },
  "attacked": {
    "class": "HorseRiding",
    "confidence": 0.25464317202568054,
    "correct": false
  },
  "purified": {
    "class": "HorseRiding",
    "confidence": 0.24485288560390472,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.44422009587287903,
    "correct": true
  },
  "attacked_quality": {
    "correct": 0,
    "n": 1,
    "accuracy": 0.0,
    "mse": 0.0008630734519101679,
    "psnr_db": 30.639522420578874,
    "motion_error": 0.0015865869354456663
  },
  "purified_quality": {
    "correct": 0,
    "n": 1,
    "accuracy": 0.0,
    "mse": 0.0007297196425497532,
    "psnr_db": 31.36843963277066,
    "motion_error": 0.001413721009157598
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 4.453000000001339,
  "classifier_weights_sha256": "c07dfd188300d6d5689b9f24c228ab0de70aacf842dfee2f512e05ad0df8ba80",
  "purifier_weights_sha256": "cd1c603e9ef423d2d4be9fc40790a1abab910945e81c3fe3d894c5cf286d761e",
  "attack_success": true,
  "restored": false,
  "previews_file": "af8d03b21e6f4a9d8cfa6e1cfa3da6ca",
  "id": "a20403c7e38f499984bfc6c77639708f"
}
```
