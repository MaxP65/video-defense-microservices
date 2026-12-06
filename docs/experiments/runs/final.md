# Финальная проверка

Сгенерировано из `artifacts/final/*-run.json` и `artifacts/final/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## api-run

```json
{
  "type": "final_api_checks",
  "status": "completed",
  "saved_frames": 8,
  "history_did_not_rerun_attack": true,
  "report_html": "passed",
  "json_export": "passed",
  "external_import": {
    "status": 200,
    "added": 0
  },
  "video_count": 72,
  "split_counts": {},
  "full_manifest": "artifacts\\final\\api-run.json"
}
```

## classifier-run

```json
{
  "created_at": "2026-12-06T14:58:29.776782+00:00",
  "type": "training",
  "model_id": "cc4884504b364c719200073ecb47050d",
  "status": "completed",
  "parameters": {
    "epochs": 40
  },
  "id": "b28b19147e9b40a8ada48695cb36b5d5",
  "code_sha256": "ef81d75f1a2f7cdb5bf9419ee044c4ec648782175f76d4fd5075ff3928cfa6cf",
  "device": "cpu",
  "config": {
    "classes": [
      "ApplyEyeMakeup",
      "BabyCrawling",
      "BasketballDunk"
    ],
    "frames": 8,
    "size": 48,
    "epochs": 40,
    "batch_size": 6,
    "learning_rate": 0.001,
    "epsilon": 0.03137254901960784,
    "seed": 42,
    "device": "auto",
    "threads": 2,
    "min_classifier_accuracy": 0.5,
    "min_mse_improvement": 0.01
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
    "initial_val_loss": 1.1105726957321167,
    "best_val_loss": 0.8188073635101318,
    "initial_train_loss": 1.1093605756759644,
    "all_finite": true,
    "gradient_norms": {
      "features.0.weight": 9.845532417297363,
      "features.0.bias": 3.451460599899292,
      "features.3.weight": 2.0404648780822754,
      "features.3.bias": 0.30716603994369507,
      "head.weight": 1.9215776920318604,
      "head.bias": 0.46893271803855896
    },
    "loss": "cross_entropy",
    "loss_weight": 1.0,
    "temporal_loss": "not used",
    "seed": 42,
    "validation": {
      "correct": 13,
      "n": 18,
      "accuracy": 0.7222222222222222
    },
    "reversed_time": {
      "correct": 13,
      "n": 18,
      "accuracy": 0.7222222222222222
    },
    "repeated_frame": {
      "correct": 12,
      "n": 18,
      "accuracy": 0.6666666666666666
    },
    "decision": "passed"
  },
  "weights_file": "59d7841e539743f3b87ef4d4744c249c",
  "weights_sha256": "7afd2c1306bd53dbdb8b2e2bcf3342398ab1629bb6509e5e1bee8ee07d59cb6e",
  "seconds": 34.24211309900011,
  "split_counts": {
    "train": 36,
    "val": 18
  },
  "full_manifest": "artifacts\\final\\classifier-run.json"
}
```

## preflight-run

```json
{
  "type": "final_preflight",
  "status": "completed",
  "date": "2026-12-06",
  "hypothesis": "the final service workflow preserves ML diagnostics and supports external import, stored results and standalone reports",
  "command": "python scripts/demo.py --epochs 40 --output artifacts/final",
  "config": "config/docker.toml",
  "training": "same classifier and purifier; Adam 0.001; batch 6; 40 epochs; no warmup; MSE weight 1; MSE weight 0 control at equal budget",
  "data": "UCF101; three classes; 36 train, 18 val, 18 test; source-group split; seed 42",
  "criteria": "pre-existing gates: val classifier accuracy >= 0.5; purifier MSE improvement >= 1%; clean accuracy and motion error not worse; finite nonzero validation gradients and finite second derivatives",
  "scope": "training diagnostics, validation technical examples, no test selection or mass robustness sweep",
  "failures": [],
  "result": "both 40-epoch CPU training runs and zero-MSE control completed; diagnostics passed; test unused",
  "split_counts": {},
  "full_manifest": "artifacts\\final\\preflight-run.json"
}
```

## purifier-run

```json
{
  "created_at": "2026-12-06T14:59:06.170113+00:00",
  "type": "training",
  "model_id": "533b7f7a884f4e3b8bbc90c6992d6d54",
  "status": "completed",
  "parameters": {
    "epochs": 40
  },
  "id": "c27a7d4416fd43e9a5971364299a4341",
  "code_sha256": "ef81d75f1a2f7cdb5bf9419ee044c4ec648782175f76d4fd5075ff3928cfa6cf",
  "device": "cpu",
  "config": {
    "classes": [
      "ApplyEyeMakeup",
      "BabyCrawling",
      "BasketballDunk"
    ],
    "frames": 8,
    "size": 48,
    "epochs": 40,
    "batch_size": 6,
    "learning_rate": 0.001,
    "epsilon": 0.03137254901960784,
    "seed": 42,
    "device": "auto",
    "threads": 2,
    "min_classifier_accuracy": 0.5,
    "min_mse_improvement": 0.01
  },
  "attack": {
    "method": "untargeted FGSM",
    "epsilon": 0.03137254901960784,
    "iterations": 1,
    "eot": 1,
    "voting": 1
  },
  "protocol": "training diagnostics; validation only; not a robustness evaluation",
  "classifier_id": "cc4884504b364c719200073ecb47050d",
  "classifier_weights_sha256": "7afd2c1306bd53dbdb8b2e2bcf3342398ab1629bb6509e5e1bee8ee07d59cb6e",
  "epoch": 40,
  "diagnostics": {
    "initial_val_loss": 0.0009048372157849371,
    "best_val_loss": 0.0006426777108572423,
    "initial_train_loss": 0.0008651419775560498,
    "all_finite": true,
    "gradient_norms": {
      "net.0.weight": 0.0017177334520965815,
      "net.0.bias": 0.0011777776526287198,
      "net.2.weight": 0.0010288566118106246,
      "net.2.bias": 0.0011839458020403981,
      "net.4.weight": 0.000944511906709522,
      "net.4.bias": 0.00338667887263
    },
    "loss": "MSE",
    "loss_weight": 1.0,
    "temporal_loss": "not used",
    "seed": 42,
    "clean": {
      "correct": 13,
      "n": 18,
      "accuracy": 0.7222222222222222
    },
    "attacked_baseline": {
      "correct": 5,
      "n": 18,
      "accuracy": 0.2777777777777778,
      "mse": 0.0009048372739925981,
      "psnr_db": 30.434295173267696,
      "motion_error": 0.0007924672099761665
    },
    "purified": {
      "correct": 8,
      "n": 18,
      "accuracy": 0.4444444444444444,
      "mse": 0.0006426777108572423,
      "psnr_db": 31.92006761890696,
      "motion_error": 0.00077962497016415
    },
    "clean_purified": {
      "correct": 14,
      "n": 18,
      "accuracy": 0.7777777777777778,
      "mse": 0.00011148731573484838,
      "psnr_db": 39.52774540864448,
      "motion_error": 4.431216439115815e-05
    },
    "zero_loss_ablation": {
      "result": {
        "correct": 5,
        "n": 18,
        "accuracy": 0.2777777777777778,
        "mse": 0.0009048372157849371,
        "psnr_db": 30.434295452646847,
        "motion_error": 0.0007924672099761665
      },
      "steps": 240,
      "epochs": 40,
      "seed": 42,
      "loss_weight": 0.0,
      "weighted_loss": 0.0,
      "gradient_norm": 0.0,
      "reason": "same initialization, batches and optimizer budget; MSE weight zero"
    },
    "temporal_context": "framewise purifier; no neighboring-frame input",
    "randomness": "deterministic inference; no random routes or voting",
    "classifier_input_gradient_norm": 0.0907120332121849,
    "classifier_second_derivative_finite": true,
    "validation_gradient_norms": {
      "net.0.weight": 0.0005629861843772233,
      "net.0.bias": 0.00033178587909787893,
      "net.2.weight": 0.0003072120889555663,
      "net.2.bias": 0.00030217805760912597,
      "net.4.weight": 0.00040577229810878634,
      "net.4.bias": 0.001263099373318255
    },
    "decision": "passed"
  },
  "weights_file": "f3519c538f36415db1cb7548e6212e64",
  "weights_sha256": "d5d7f424a4a0bcebb579b81727c6f3558a6fa2503eac82f9ff8b118ac1c5ddcb",
  "seconds": 55.84740095699999,
  "split_counts": {
    "train": 36,
    "val": 18
  },
  "full_manifest": "artifacts\\final\\purifier-run.json"
}
```

## runtime-run

```json
{
  "type": "final_runtime",
  "status": "completed",
  "containers": [
    {
      "Service": "collector",
      "ID": "03182f28371c",
      "Image": "vcr-microservices-collector",
      "State": "running",
      "Health": "healthy"
    },
    {
      "Service": "master",
      "ID": "70e27b2df8a0",
      "Image": "vcr-microservices-master",
      "State": "running",
      "Health": "healthy"
    },
    {
      "Service": "ml",
      "ID": "379606c71f9e",
      "Image": "vcr-microservices-ml",
      "State": "running",
      "Health": "healthy"
    },
    {
      "Service": "storage",
      "ID": "a70f96f8967e",
      "Image": "vcr-microservices-storage",
      "State": "running",
      "Health": "healthy"
    },
    {
      "Service": "visualization",
      "ID": "c0c635bda68b",
      "Image": "vcr-microservices-visualization",
      "State": "running",
      "Health": "healthy"
    }
  ],
  "split_counts": {},
  "full_manifest": "artifacts\\final\\runtime-run.json"
}
```

## ui-run

```json
{
  "type": "final_ui_checks",
  "status": "completed",
  "date": "2026-12-06",
  "verified": [
    "overview and five service indicators",
    "data search: 6 validation Basketball clips",
    "live training progress and loss plot",
    "saved experiment opened from history",
    "synchronized player: frame 8/8",
    "HTML report downloaded via UI",
    "training diagnostics dialog",
    "no browser console errors"
  ],
  "screenshots": "artifacts/final/overview.jpg",
  "report_viewer": "download and HTML content checked; opening file:// in the browser is not available",
  "responsive": "desktop checked; narrow form checked initially at 390px, final menu recheck not confirmed by viewport tool",
  "split_counts": {},
  "full_manifest": "artifacts\\final\\ui-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T15:00:03.334366+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "39ef5e5dba63403a8da503d504dd2c21",
  "classifier_id": "cc4884504b364c719200073ecb47050d",
  "purifier_id": "533b7f7a884f4e3b8bbc90c6992d6d54",
  "epsilon": 0.03137254901960784,
  "adaptive": false,
  "split": "val",
  "true_class": "ApplyEyeMakeup",
  "video_name": "v_ApplyEyeMakeup_g25_c01.avi",
  "n": 1,
  "protocol": "classifier-only FGSM; technical demo",
  "admission": "passed",
  "clean": {
    "class": "ApplyEyeMakeup",
    "confidence": 0.4134950041770935,
    "correct": true
  },
  "attacked": {
    "class": "BasketballDunk",
    "confidence": 0.6248641610145569,
    "correct": false
  },
  "purified": {
    "class": "BasketballDunk",
    "confidence": 0.4219617545604706,
    "correct": false
  },
  "clean_purified": {
    "class": "ApplyEyeMakeup",
    "confidence": 0.4215259850025177,
    "correct": true
  },
  "attacked_quality": {
    "correct": 0,
    "n": 1,
    "accuracy": 0.0,
    "mse": 0.0009043331956490874,
    "psnr_db": 30.43671527079164,
    "motion_error": 0.0005278231110423803
  },
  "purified_quality": {
    "correct": 0,
    "n": 1,
    "accuracy": 0.0,
    "mse": 0.0004815140273422003,
    "psnr_db": 33.17391056600553,
    "motion_error": 0.0004982608952559531
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 0.644911731999855,
  "classifier_weights_sha256": "7afd2c1306bd53dbdb8b2e2bcf3342398ab1629bb6509e5e1bee8ee07d59cb6e",
  "purifier_weights_sha256": "d5d7f424a4a0bcebb579b81727c6f3558a6fa2503eac82f9ff8b118ac1c5ddcb",
  "attack_success": true,
  "restored": false,
  "previews_file": "9bd5c8ecf7d64b66b51c369f2eac7c5f",
  "id": "a5f372d6adb0428889d92a90a84ecc49"
}
```
