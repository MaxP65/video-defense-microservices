# Первый smoke: ошибка AVI

Сгенерировано из `artifacts/expanded-smoke/*-run.json` и `artifacts/expanded-smoke/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## classifier-run

```json
{
  "created_at": "2026-12-06T15:57:40.884719+00:00",
  "type": "training",
  "model_id": "f88367b20b8d405b8673c8e4699ec57c",
  "status": "failed",
  "parameters": {
    "epochs": 1
  },
  "id": "a8762171c8da4b0cb787ef3166d39beb",
  "pretrained_weights": {
    "url": "https://download.pytorch.org/models/resnet18-f37072fd.pth",
    "sha256": "f37072fd47e89c5e827621c5baffa7500819f7896bbacec160b1a16c560e07ec"
  },
  "code_sha256": "d1a0050260a071363bda411d3023952c329e1e184f1d024eac731210a5aa6b5c",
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
  "error": "cannot decode video",
  "seconds": 4.718000000000757,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\expanded-smoke\\classifier-run.json"
}
```
