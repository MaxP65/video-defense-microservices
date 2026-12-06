# unet

Сгенерировано из `artifacts/unet/*-run.json` и `artifacts/unet/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## interrupted-run

```json
{
  "created_at": "2026-12-06T17:20:45.379094+00:00",
  "type": "training",
  "model_id": "ab1ded120b134b619a93cb565529318e",
  "status": "interrupted",
  "parameters": {
    "epochs": 20
  },
  "id": "8cdb3f16fd714645a780b1240d9aefa0",
  "code_sha256": "3bb15bc862e1703c54455049d41eaa33591444fc6e7c68e9756cd94fc1de3ca7",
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
    "epochs": 20,
    "batch_size": 2,
    "learning_rate": 0.001,
    "epsilon": 0.03137254901960784,
    "seed": 42,
    "device": "auto",
    "threads": 2,
    "min_classifier_accuracy": 0.5,
    "min_mse_improvement": 0.01
  },
  "model_architecture": "unet-semantic",
  "initialization": "seeded residual; identity output",
  "environment": {
    "torch": "2.4.1+cu121",
    "cuda": "12.1"
  },
  "attack": {
    "method": "classifier-only FGSM",
    "train_epsilons": [
      0,
      0.00784313725490196,
      0.00784313725490196,
      0.01568627450980392
    ],
    "diagnostic_epsilons": [
      0.00784313725490196,
      0.01568627450980392,
      0.03137254901960784
    ],
    "iterations": 1,
    "eot": 1,
    "voting": 1
  },
  "protocol": "training diagnostics; validation only; not a robustness evaluation",
  "previous_model_id": "814315fbdd9f49a08f86f760aefbe8ea",
  "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
  "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "objective": {
    "weights": {
      "mse": 1.0,
      "semantic": 0.001
    },
    "warmup_epochs": 2,
    "training_budgets": [
      0,
      2,
      2,
      4
    ],
    "adaptive_training": "not used; fixed classifier-only FGSM on train",
    "selection": "clean >= baseline and clean/FGSM2 PSNR >=35 dB; maximize FGSM2 correct, then minimize validation MSE + 0.001 CE"
  },
  "classifier_weights_frozen": true,
  "initial_weights_sha256": "7a5b417bfa62043569e4f2270336d2d61663d894fcdb74232cfa0a2f22eff448",
  "epoch": 14,
  "diagnostic_stage": "full",
  "ablation_progress": {
    "variant": "full",
    "epoch": 14,
    "total": 20
  },
  "error": "user selected pretrained FastDVDnet; U-Net work stopped; partial result",
  "checkpoint_status": "no completed full checkpoint; smoke checkpoints retained",
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\unet\\interrupted-run.json"
}
```
