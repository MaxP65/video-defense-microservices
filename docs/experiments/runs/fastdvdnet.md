# fastdvdnet

Сгенерировано из `artifacts/fastdvdnet/*-run.json` и `artifacts/fastdvdnet/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## classifier-run

```json
{
  "created_at": "2026-12-06T17:36:20.754222+00:00",
  "type": "training",
  "model_id": "903228104de64327a9bf9c2c638a5449",
  "status": "completed",
  "parameters": {
    "epochs": 40
  },
  "id": "58c94dabce1f41c68e59644292db152b",
  "pretrained_weights": {
    "url": "https://download.pytorch.org/models/resnet18-f37072fd.pth",
    "sha256": "f37072fd47e89c5e827621c5baffa7500819f7896bbacec160b1a16c560e07ec"
  },
  "code_sha256": "a34b3af8904ec6c9e7c4665ee60f6cb0488cf42e1d2cb49864507dbbed9fa959",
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
    "initial_val_loss": 2.228435778617859,
    "best_val_loss": 0.2952226806470814,
    "initial_train_loss": 2.2773610750834146,
    "all_finite": true,
    "gradient_norms": {
      "temporal.0.weight": 0.030531559139490128,
      "temporal.0.bias": 0.0007670061895623803,
      "head.weight": 0.07717984169721603,
      "head.bias": 0.0015866663306951523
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
      "correct": 54,
      "n": 60,
      "accuracy": 0.9
    },
    "repeated_frame": {
      "correct": 52,
      "n": 60,
      "accuracy": 0.8666666666666667
    },
    "decision": "passed"
  },
  "weights_file": "98aeb48374834f02b24395c917f6a3c9",
  "weights_sha256": "b63a6c7450f067883fa07990376693cc908035710773992d0b50de9a09469f8b",
  "seconds": 58.54699999999866,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\fastdvdnet\\classifier-run.json"
}
```

## evaluation-run

```json
{
  "type": "evaluation",
  "status": "completed",
  "protocol": "contiguous validation only; frozen FastDVDnet sigma5; exact adaptive gradients; no robustness guarantee",
  "n": 60,
  "sampling": "contiguous",
  "noise_sigma": 5,
  "classifier_id": "903228104de64327a9bf9c2c638a5449",
  "purifier_id": "51d520edb047487f9aa9483454d9b4a8",
  "classifier_weights_sha256": "b63a6c7450f067883fa07990376693cc908035710773992d0b50de9a09469f8b",
  "purifier_weights_sha256": "ea465b9854328ff1689d0f2bb270f907b72d8bcac22654c756f8ce325f6a35d2",
  "clean": {
    "correct": 54,
    "n": 60,
    "accuracy": 0.9
  },
  "clean_defended": {
    "correct": 53,
    "n": 60,
    "accuracy": 0.8833333333333333,
    "mse": 3.94682106464946e-05,
    "psnr_db": 44.0375256258267,
    "motion_error": 4.2133631389636624e-05
  },
  "cases": [
    {
      "attack": "classifier-only FGSM",
      "epsilon": 0.00784313725490196,
      "n": 60,
      "defended": {
        "correct": 7,
        "n": 60,
        "accuracy": 0.11666666666666667,
        "mse": 4.696314535976853e-05,
        "psnr_db": 43.282428238846826,
        "motion_error": 4.842210316079824e-05
      },
      "clean_eligible": 53,
      "attack_success_on_clean_pipeline": 46,
      "linf": 0.007843166589736938,
      "steps_per_restart": 1,
      "restarts": 1,
      "mean_total_steps": 1,
      "seconds": 20.281000000002678
    },
    {
      "attack": "adaptive FGSM",
      "epsilon": 0.00784313725490196,
      "n": 60,
      "defended": {
        "correct": 4,
        "n": 60,
        "accuracy": 0.06666666666666667,
        "mse": 6.359357503242791e-05,
        "psnr_db": 41.965867596489765,
        "motion_error": 5.717715830542147e-05
      },
      "clean_eligible": 53,
      "attack_success_on_clean_pipeline": 49,
      "linf": 0.007843166589736938,
      "steps_per_restart": 1,
      "restarts": 1,
      "mean_total_steps": 1,
      "seconds": 40.34399999999732
    },
    {
      "attack": "classifier-only FGSM",
      "epsilon": 0.01568627450980392,
      "n": 60,
      "defended": {
        "correct": 2,
        "n": 60,
        "accuracy": 0.03333333333333333,
        "mse": 8.451232837008623e-05,
        "psnr_db": 40.73079933031867,
        "motion_error": 7.606872435038289e-05
      },
      "clean_eligible": 53,
      "attack_success_on_clean_pipeline": 51,
      "linf": 0.01568630337715149,
      "steps_per_restart": 1,
      "restarts": 1,
      "mean_total_steps": 1,
      "seconds": 20.235000000000582
    },
    {
      "attack": "adaptive FGSM",
      "epsilon": 0.01568627450980392,
      "n": 60,
      "defended": {
        "correct": 3,
        "n": 60,
        "accuracy": 0.05,
        "mse": 0.00014669761294499039,
        "psnr_db": 38.33576952913725,
        "motion_error": 0.00010902997698091592
      },
      "clean_eligible": 53,
      "attack_success_on_clean_pipeline": 50,
      "linf": 0.01568630337715149,
      "steps_per_restart": 1,
      "restarts": 1,
      "mean_total_steps": 1,
      "seconds": 40.32800000000134
    },
    {
      "attack": "classifier-only FGSM",
      "epsilon": 0.03137254901960784,
      "n": 60,
      "defended": {
        "correct": 3,
        "n": 60,
        "accuracy": 0.05,
        "mse": 0.00043421773589216175,
        "psnr_db": 33.62292441492408,
        "motion_error": 0.00040077243465930223
      },
      "clean_eligible": 53,
      "attack_success_on_clean_pipeline": 50,
      "linf": 0.03137257695198059,
      "steps_per_restart": 1,
      "restarts": 1,
      "mean_total_steps": 1,
      "seconds": 20.1559999999954
    },
    {
      "attack": "adaptive FGSM",
      "epsilon": 0.03137254901960784,
      "n": 60,
      "defended": {
        "correct": 4,
        "n": 60,
        "accuracy": 0.06666666666666667,
        "mse": 0.0005839361343532801,
        "psnr_db": 32.33634649488083,
        "motion_error": 0.00040194542234530675
      },
      "clean_eligible": 53,
      "attack_success_on_clean_pipeline": 49,
      "linf": 0.03137257695198059,
      "steps_per_restart": 1,
      "restarts": 1,
      "mean_total_steps": 1,
      "seconds": 41.187000000005355
    },
    {
      "attack": "adaptive PGD",
      "epsilon": 0.00784313725490196,
      "n": 60,
      "defended": {
        "correct": 0,
        "n": 60,
        "accuracy": 0.0,
        "mse": 5.733291230474909e-05,
        "psnr_db": 42.415959970748276,
        "motion_error": 5.246644608026448e-05
      },
      "clean_eligible": 53,
      "attack_success_on_clean_pipeline": 53,
      "linf": 0.007843166589736938,
      "steps_per_restart": 10,
      "restarts": 2,
      "mean_total_steps": 20,
      "seconds": 806.1879999999946
    }
  ],
  "seed": 42,
  "eot": 1,
  "voting": 1,
  "ordinary_baselines": {
    "2": {
      "classifier": {
        "correct": 3,
        "n": 60,
        "accuracy": 0.05
      },
      "seconds": 2.7810000000026776,
      "n": 60,
      "epsilon": 0.00784313725490196,
      "steps": 1,
      "linf": 0.007843166589736938
    },
    "4": {
      "classifier": {
        "correct": 3,
        "n": 60,
        "accuracy": 0.05
      },
      "seconds": 1.860000000000582,
      "n": 60,
      "epsilon": 0.01568627450980392,
      "steps": 1,
      "linf": 0.01568630337715149
    },
    "8": {
      "classifier": {
        "correct": 8,
        "n": 60,
        "accuracy": 0.13333333333333333
      },
      "seconds": 1.8279999999940628,
      "n": 60,
      "epsilon": 0.03137254901960784,
      "steps": 1,
      "linf": 0.03137257695198059
    }
  },
  "command": "python -u artifacts/evaluate_fastdvdnet.py; python -u artifacts/complete_fastdvdnet.py",
  "baseline_note": "adaptive attack targets the defended pipeline; classifier-only baselines are separate attacks, not raw predictions on adaptive inputs",
  "completed_at": "2026-12-06T18:10:21.682002+00:00",
  "id": "fastdvdnet-sigma5-validation-pgd",
  "split": "val",
  "split_manifest": "artifacts/fastdvdnet/classifier-run.json: splits.val (same 60 source videos)",
  "attack_description": "untargeted Linf; all eight input frames attacked; PGD alpha=epsilon/4; restart0 clean, restart1 uniform random; select misclassification first then cross-entropy over every updated point; 10 gradient steps per restart; 20 total, no early stopping",
  "limitations": "validation experiment only; deterministic EOT1/voting1; no transfer or test evaluation; sigma15 did not pass clean-quality admission and was not included in adaptive sweep",
  "script_sha256": {
    "evaluate_fastdvdnet.py": "bbc18fee448629a9819cda9fa07bf6a846365e47de5142593caaf879bc33f73b",
    "complete_fastdvdnet.py": "37953f620db993de85e3f211a13310df940ea94602df94c91a0bc4e0cdf10756"
  },
  "source_archive": "artifacts/fastdvdnet/source-evaluation.zip",
  "source_archive_sha256": "d736de4506899045a6a5edf074a9a4b790bf86014b14938c9d1a387187667d12",
  "split_counts": {},
  "full_manifest": "artifacts\\fastdvdnet\\evaluation-run.json"
}
```

## purifier-run

```json
{
  "created_at": "2026-12-06T17:37:20.452426+00:00",
  "type": "preparation",
  "model_id": "9fce6eca42a1428cb0f9b551ad048559",
  "status": "completed",
  "parameters": {
    "epochs": 0,
    "noise_sigma": 10.0
  },
  "id": "ba2d573bf1554ae498af85de3b585f9c",
  "stage": "validation diagnostics",
  "code_sha256": "a34b3af8904ec6c9e7c4665ee60f6cb0488cf42e1d2cb49864507dbbed9fa959",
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
  "noise_sigma": 10.0,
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
      "mse": 9.003401379838275e-05,
      "psnr_db": 40.45593388180127,
      "motion_error": 0.00010051555254904087
    },
    "gaussian_baseline": {
      "correct": 52,
      "n": 60,
      "accuracy": 0.8666666666666667,
      "mse": 0.0014156647104149064,
      "psnr_db": 28.49039593863147,
      "motion_error": 0.0027732289241005977
    },
    "gaussian_purified": {
      "correct": 52,
      "n": 60,
      "accuracy": 0.8666666666666667,
      "mse": 0.0001137027912288128,
      "psnr_db": 39.44228873919196,
      "motion_error": 0.00014372457868982262
    },
    "repeated_center_ablation": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9,
      "mse": 0.0002642562253943955,
      "psnr_db": 35.77974772714626,
      "motion_error": 0.000491221600289767
    },
    "noise_sigma": 10.0,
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
        4.567389260046184e-05,
        0.0004736949922516942,
        0.0063060736283659935,
        0.0004839720786549151,
        3.596598980948329e-05,
        0.0,
        0.0
      ],
      "classifier_input_norm": 430.38720703125,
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
          "correct": 22,
          "n": 60,
          "accuracy": 0.36666666666666664,
          "mse": 9.230079352467631e-05,
          "psnr_db": 40.34794565258955,
          "motion_error": 0.00010201419257403662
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
      "correct": 22,
      "n": 60,
      "accuracy": 0.36666666666666664,
      "mse": 9.230079352467631e-05,
      "psnr_db": 40.34794565258955,
      "motion_error": 0.00010201419257403662
    },
    "primary_epsilon": 0.00784313725490196,
    "temporal_context": "five true neighboring frames from one contiguous 8-frame clip; reflect boundaries; no clean external frames",
    "randomness": "deterministic inference; EOT 1; voting 1",
    "seed": 42
  },
  "weights_file": "b063e1afe3af48949f8b723db449dd5e",
  "weights_sha256": "ea465b9854328ff1689d0f2bb270f907b72d8bcac22654c756f8ce325f6a35d2",
  "seconds": 60.375,
  "split_counts": {
    "val": 60
  },
  "full_manifest": "artifacts\\fastdvdnet\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T17:38:35.827429+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "903228104de64327a9bf9c2c638a5449",
  "purifier_id": "9fce6eca42a1428cb0f9b551ad048559",
  "epsilon": 0.03137254901960784,
  "adaptive": false,
  "split": "val",
  "true_class": "BasketballDunk",
  "video_name": "v_BasketballDunk_g05_c01.avi",
  "n": 1,
  "sampling": "contiguous",
  "noise_sigma": 10.0,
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
    "confidence": 0.32317009568214417,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9994021654129028,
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
    "mse": 0.00031135452445596457,
    "psnr_db": 35.067448189357336,
    "motion_error": 0.00032620958518236876
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 12.75,
  "classifier_weights_sha256": "b63a6c7450f067883fa07990376693cc908035710773992d0b50de9a09469f8b",
  "purifier_weights_sha256": "ea465b9854328ff1689d0f2bb270f907b72d8bcac22654c756f8ce325f6a35d2",
  "attack_success": false,
  "restored": false,
  "previews_file": "b58bdb3793bf4282b52d5935dc693d3a",
  "id": "7181675c45584f7483505a07f579aaab"
}
```
