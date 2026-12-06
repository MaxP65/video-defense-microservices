# 10 классов: 224×168

Сгенерировано из `artifacts/expanded/*-run.json` и `artifacts/expanded/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## classifier-run

```json
{
  "created_at": "2026-12-06T16:01:40.870927+00:00",
  "type": "training",
  "model_id": "d36715ae4e4245779f43991cb9c821a2",
  "status": "completed",
  "parameters": {
    "epochs": 40
  },
  "id": "c2ac358ec84e46999cf107fe389abcef",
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
  "epoch": 40,
  "diagnostics": {
    "initial_val_loss": 2.2383392651875815,
    "best_val_loss": 0.23447024375976375,
    "initial_train_loss": 2.2734039465586346,
    "all_finite": true,
    "gradient_norms": {
      "temporal.0.weight": 0.028324637562036514,
      "temporal.0.bias": 0.000721715041436255,
      "head.weight": 0.0744568258523941,
      "head.bias": 0.0014739672187715769
    },
    "loss": "cross_entropy",
    "loss_weight": 1.0,
    "temporal_loss": "not used",
    "seed": 42,
    "validation": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9
    },
    "reversed_time": {
      "correct": 55,
      "n": 60,
      "accuracy": 0.9166666666666666
    },
    "repeated_frame": {
      "correct": 52,
      "n": 60,
      "accuracy": 0.8666666666666667
    },
    "decision": "passed"
  },
  "weights_file": "3acd9f89c910427fb4a278cffac68a77",
  "weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "seconds": 58.93800000000192,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\expanded\\classifier-run.json"
}
```

## docker-run

```json
{
  "type": "infrastructure",
  "status": "passed",
  "protocol": "Docker CPU inference and authorization; two fixed validation examples; not a robustness evaluation",
  "videos": 240,
  "models": 2,
  "resolution": [
    224,
    168
  ],
  "checks": [
    "anonymous 401",
    "wrong password 401",
    "all internal services ok",
    "duplicate import added 0",
    "epsilon zero exact identity",
    "adaptive gradient attack budget",
    "eight 224x168 PNG frames for each variant",
    "history without rerun",
    "HTML and JSON downloads",
    "viewer 403 for writes",
    "logout revokes session"
  ],
  "examples": [
    {
      "created_at": "2026-12-06T16:08:49.592194+00:00",
      "type": "experiment",
      "status": "completed",
      "video_id": "b462889e685a4042b853ff13d7e02f81",
      "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
      "purifier_id": "814315fbdd9f49a08f86f760aefbe8ea",
      "epsilon": 0.0,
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
        "confidence": 0.999524712562561,
        "correct": true
      },
      "attacked": {
        "class": "BasketballDunk",
        "confidence": 0.999524712562561,
        "correct": true
      },
      "purified": {
        "class": "BasketballDunk",
        "confidence": 0.9995242357254028,
        "correct": true
      },
      "clean_purified": {
        "class": "BasketballDunk",
        "confidence": 0.9995242357254028,
        "correct": true
      },
      "attacked_quality": {
        "correct": 1,
        "n": 1,
        "accuracy": 1.0,
        "mse": 0.0,
        "psnr_db": 120.0,
        "motion_error": 0.0
      },
      "purified_quality": {
        "correct": 1,
        "n": 1,
        "accuracy": 1.0,
        "mse": 0.00018529144290369004,
        "psnr_db": 37.32144636728161,
        "motion_error": 0.0003193184093106538
      },
      "linf": 0.0,
      "iterations": 1,
      "eot": 1,
      "voting": 1,
      "seconds": 7.229325467999843,
      "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
      "purifier_weights_sha256": "a52554e89df4175bfb43c2d93d0ea19e6f601efdd19522454baed4e85fc2970c",
      "attack_success": false,
      "restored": false,
      "previews_file": "26b75eb3824a4df0ac408443f8aa0adc",
      "id": "a5e681059aea4b448d740da2e5c31643"
    },
    {
      "created_at": "2026-12-06T16:08:54.778555+00:00",
      "type": "experiment",
      "status": "completed",
      "video_id": "b462889e685a4042b853ff13d7e02f81",
      "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
      "purifier_id": "814315fbdd9f49a08f86f760aefbe8ea",
      "epsilon": 0.03137254901960784,
      "adaptive": true,
      "split": "val",
      "true_class": "BasketballDunk",
      "video_name": "v_BasketballDunk_g05_c01.avi",
      "n": 1,
      "resolution": [
        224,
        168
      ],
      "protocol": "adaptive FGSM",
      "admission": "passed",
      "clean": {
        "class": "BasketballDunk",
        "confidence": 0.999524712562561,
        "correct": true
      },
      "attacked": {
        "class": "Diving",
        "confidence": 0.48063868284225464,
        "correct": false
      },
      "purified": {
        "class": "Diving",
        "confidence": 0.5521548986434937,
        "correct": false
      },
      "clean_purified": {
        "class": "BasketballDunk",
        "confidence": 0.9995242357254028,
        "correct": true
      },
      "attacked_quality": {
        "correct": 0,
        "n": 1,
        "accuracy": 0.0,
        "mse": 0.000762560055591166,
        "psnr_db": 31.177259476732626,
        "motion_error": 0.0014550583437085152
      },
      "purified_quality": {
        "correct": 0,
        "n": 1,
        "accuracy": 0.0,
        "mse": 0.0005292438436299562,
        "psnr_db": 32.76344185161341,
        "motion_error": 0.0009692388121038675
      },
      "linf": 0.03137257695198059,
      "iterations": 1,
      "eot": 1,
      "voting": 1,
      "seconds": 4.095498339000187,
      "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
      "purifier_weights_sha256": "a52554e89df4175bfb43c2d93d0ea19e6f601efdd19522454baed4e85fc2970c",
      "attack_success": true,
      "restored": null,
      "previews_file": "0fc8bfd68e464c8f958e281bf0110341",
      "id": "343d2a8c29ef4fdf8085f5830b11e057"
    }
  ],
  "split_counts": {},
  "full_manifest": "artifacts\\expanded\\docker-run.json"
}
```

## purifier-run

```json
{
  "created_at": "2026-12-06T16:02:44.275868+00:00",
  "type": "training",
  "model_id": "814315fbdd9f49a08f86f760aefbe8ea",
  "status": "completed",
  "parameters": {
    "epochs": 40
  },
  "id": "d9bebfce9f9f4c198fb508b33682cfa6",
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
  "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
  "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "epoch": 40,
  "diagnostics": {
    "initial_val_loss": 0.0009208237868733704,
    "best_val_loss": 0.0002512110174090291,
    "initial_train_loss": 0.0009134561211491624,
    "all_finite": true,
    "gradient_norms": {
      "net.0.weight": 0.0003921248426195234,
      "net.0.bias": 0.0001843687641667202,
      "net.2.weight": 0.00022741931024938822,
      "net.2.bias": 0.0001250079949386418,
      "net.4.weight": 0.0005847893771715462,
      "net.4.bias": 0.0006889491924084723
    },
    "loss": "MSE",
    "loss_weight": 1.0,
    "temporal_loss": "not used",
    "seed": 42,
    "clean": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9
    },
    "attacked_baseline": {
      "correct": 8,
      "n": 60,
      "accuracy": 0.13333333333333333,
      "mse": 0.0009208237635903061,
      "psnr_db": 30.358234814471498,
      "motion_error": 0.0017236712854355573
    },
    "purified": {
      "correct": 2,
      "n": 60,
      "accuracy": 0.03333333333333333,
      "mse": 0.0002512110174090291,
      "psnr_db": 35.999613175820514,
      "motion_error": 0.0004441541503183544
    },
    "clean_purified": {
      "correct": 56,
      "n": 60,
      "accuracy": 0.9333333333333333,
      "mse": 0.00010745112934576659,
      "psnr_db": 39.687890155745194,
      "motion_error": 0.00017290465839323588
    },
    "zero_loss_ablation": {
      "result": {
        "correct": 8,
        "n": 60,
        "accuracy": 0.13333333333333333,
        "mse": 0.0009208237868733704,
        "psnr_db": 30.358234704659974,
        "motion_error": 0.0017236712466304502
      },
      "steps": 1200,
      "epochs": 40,
      "seed": 42,
      "loss_weight": 0.0,
      "weighted_loss": 0.0,
      "gradient_norm": 0.0,
      "reason": "same initialization, batches and optimizer budget; MSE weight zero"
    },
    "temporal_context": "framewise purifier; no neighboring-frame input",
    "randomness": "deterministic inference; no random routes or voting",
    "classifier_input_gradient_norm": 163.30812072753906,
    "classifier_second_derivative_finite": true,
    "validation_gradient_norms": {
      "net.0.weight": 0.00028352008666843176,
      "net.0.bias": 0.00010721060243668035,
      "net.2.weight": 0.0001975734339794144,
      "net.2.bias": 0.00011109094339190051,
      "net.4.weight": 0.0008694358984939754,
      "net.4.bias": 0.0011023652041330934
    },
    "decision": "passed"
  },
  "weights_file": "5cabf0c4b01c4a02bdde31f7bc92e8c4",
  "weights_sha256": "a52554e89df4175bfb43c2d93d0ea19e6f601efdd19522454baed4e85fc2970c",
  "seconds": 161.875,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\expanded\\purifier-run.json"
}
```

## ui-run

```json
{
  "type": "interface",
  "status": "passed",
  "protocol": "manual browser verification; not a robustness evaluation",
  "checks": [
    "official unmodified SVG logo",
    "white blue theme after normal reload with old cached assets",
    "catalog 240 clips and 10 Russian class labels",
    "class and split filters",
    "saved run restores video models epsilon and adaptive mode",
    "new Surfing validation experiment from GUI",
    "three synchronized 224x168 previews",
    "desktop and narrow layout",
    "no browser console errors"
  ],
  "run_id": "e943ca5e7ffc4645af7c8549ebe8c9c5",
  "screenshot": "artifacts/expanded-ui.jpg",
  "split_counts": {},
  "full_manifest": "artifacts\\expanded\\ui-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T16:05:33.078009+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
  "purifier_id": "814315fbdd9f49a08f86f760aefbe8ea",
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
    "confidence": 0.999524712562561,
    "correct": true
  },
  "attacked": {
    "class": "BasketballDunk",
    "confidence": 0.32476237416267395,
    "correct": true
  },
  "purified": {
    "class": "Diving",
    "confidence": 0.3964589238166809,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9995241165161133,
    "correct": true
  },
  "attacked_quality": {
    "correct": 1,
    "n": 1,
    "accuracy": 1.0,
    "mse": 0.0008632002281956375,
    "psnr_db": 30.638884535150286,
    "motion_error": 0.0015815021470189095
  },
  "purified_quality": {
    "correct": 0,
    "n": 1,
    "accuracy": 0.0,
    "mse": 0.0003639507049228996,
    "psnr_db": 34.389574351139665,
    "motion_error": 0.0006685539847239852
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 4.171999999998661,
  "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "purifier_weights_sha256": "a52554e89df4175bfb43c2d93d0ea19e6f601efdd19522454baed4e85fc2970c",
  "attack_success": false,
  "restored": false,
  "previews_file": "22069f0eafcf41b6a5f212fb56c6cecd",
  "id": "0c2b0eebfdbf4cec9dea0f29aeffd1a9"
}
```
