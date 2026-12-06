# focused-smoke

Сгенерировано из `artifacts/focused-smoke/*-run.json` и `artifacts/focused-smoke/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## purifier-run

```json
{
  "created_at": "2026-12-06T16:45:39.185884+00:00",
  "type": "training",
  "model_id": "2d1634b60bc84be3a443853f89c73fb7",
  "status": "completed",
  "parameters": {
    "epochs": 1
  },
  "id": "13f397c8636e4053a864d2ead4c18681",
  "code_sha256": "c711f16fbeba0893abbbe8b68a0469b907ee9d8e76378fc1c0ce8a95d9b96105",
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
    "batch_size": 2,
    "learning_rate": 0.001,
    "epsilon": 0.03137254901960784,
    "seed": 42,
    "device": "auto",
    "threads": 2,
    "min_classifier_accuracy": 0.5,
    "min_mse_improvement": 0.01
  },
  "model_architecture": "residual64-depth5",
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
  "objective": {
    "weights": {
      "mse": 1.0,
      "semantic": 0.001
    },
    "warmup_epochs": 0,
    "training_budgets": [
      0,
      2,
      2,
      4
    ],
    "adaptive_training": "not used; fixed classifier-only FGSM on train",
    "selection": "common validation MSE + 0.001 CE; clean/2/2/4"
  },
  "classifier_weights_frozen": true,
  "initial_weights_sha256": "b0d9e9260631cbd794a820146282579f22b15905c9108420cc01f5260409569c",
  "epoch": 1,
  "diagnostic_stage": "without_semantic",
  "ablation_progress": {
    "variant": "without_semantic",
    "epoch": 1,
    "total": 1
  },
  "diagnostics": {
    "decision": "inconclusive",
    "checks": {
      "classifier": true,
      "clean_preserved": true,
      "two_pixel_accuracy": false,
      "mse_improvement": false,
      "mse_ablation": false,
      "two_pixel_quality": true,
      "component_gradients": true,
      "input_gradients": true,
      "classifier_frozen": true
    },
    "loss": "MSE + semantic cross_entropy",
    "loss_weights": {
      "mse": 1.0,
      "semantic": 0.001
    },
    "initial_val_loss": 0.005029691544135372,
    "best_val_loss": 0.004921395512278954,
    "all_finite": true,
    "clean": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9
    },
    "clean_purified": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9,
      "mse": 9.266505173097054e-05,
      "psnr_db": 40.33084027475395,
      "motion_error": 3.42030262724317e-05
    },
    "attacked_baseline": {
      "correct": 8,
      "n": 60,
      "accuracy": 0.13333333333333333,
      "mse": 0.0009208205815715094,
      "psnr_db": 30.35824982207281,
      "motion_error": 0.0017236708973844847
    },
    "purified": {
      "correct": 6,
      "n": 60,
      "accuracy": 0.1,
      "mse": 0.0009848552542583396,
      "psnr_db": 30.06627593762429,
      "motion_error": 0.0017248216434381902
    },
    "ordinary_fgsm": {
      "2": {
        "baseline": {
          "correct": 4,
          "n": 60,
          "accuracy": 0.06666666666666667,
          "mse": 5.820225560455583e-05,
          "psnr_db": 42.350601841193594,
          "motion_error": 0.00010930807669258986
        },
        "previous": {
          "correct": 16,
          "n": 60,
          "accuracy": 0.26666666666666666,
          "mse": 0.00011488217921093261,
          "psnr_db": 39.397473348504995,
          "motion_error": 0.00018729802601834915
        },
        "full": {
          "correct": 6,
          "n": 60,
          "accuracy": 0.1,
          "mse": 0.00014954556463635526,
          "psnr_db": 38.25226463157713,
          "motion_error": 0.00014117574246483855
        }
      },
      "4": {
        "baseline": {
          "correct": 3,
          "n": 60,
          "accuracy": 0.05,
          "mse": 0.00023168645711848512,
          "psnr_db": 36.3509935149534,
          "motion_error": 0.00043442189538230497
        },
        "previous": {
          "correct": 7,
          "n": 60,
          "accuracy": 0.11666666666666667,
          "mse": 0.00013791476012556814,
          "psnr_db": 38.60389251604782,
          "motion_error": 0.00023134240424648548
        },
        "full": {
          "correct": 6,
          "n": 60,
          "accuracy": 0.1,
          "mse": 0.0003175647871103138,
          "psnr_db": 34.98167659933586,
          "motion_error": 0.0004600509157171473
        }
      },
      "8": {
        "baseline": {
          "correct": 8,
          "n": 60,
          "accuracy": 0.13333333333333333,
          "mse": 0.0009208205815715094,
          "psnr_db": 30.35824982207281,
          "motion_error": 0.0017236708973844847
        },
        "previous": {
          "correct": 2,
          "n": 60,
          "accuracy": 0.03333333333333333,
          "mse": 0.0002512186654106093,
          "psnr_db": 35.99948095891544,
          "motion_error": 0.0004441565930998574
        },
        "full": {
          "correct": 6,
          "n": 60,
          "accuracy": 0.1,
          "mse": 0.0009848552542583396,
          "psnr_db": 30.06627593762429,
          "motion_error": 0.0017248216434381902
        }
      }
    },
    "ablations": {
      "full": {
        "initial_val_loss": 0.005029691544135372,
        "best_val_loss": 0.004921395512278954,
        "initial_components": {
          "mse": {
            "raw": 8.868586992321072e-05,
            "weight": 1.0,
            "weighted": 8.868586992321072e-05,
            "gradient_norm": 0.00028195620219548674,
            "weighted_gradient_norm": 0.00028195620219548674,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 0.00010801987809827551,
              "net.8.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.001,
            "weighted": 0.004735756386353751,
            "gradient_norm": 3.9730583401933552,
            "weighted_gradient_norm": 0.003973058340193355,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 1.933694839477539,
              "net.8.bias": 3.4707372188568115
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 0.00018371408186794723,
            "weight": 1.0,
            "weighted": 0.00018371408186794723,
            "gradient_norm": 0.0059163668946067205,
            "weighted_gradient_norm": 0.0059163668946067205,
            "gradient_norms": {
              "net.0.weight": 0.00023520088871009648,
              "net.0.bias": 0.0001920495560625568,
              "net.2.weight": 0.00029692729003727436,
              "net.2.bias": 0.00017821344954427332,
              "net.4.weight": 0.0002712867280934006,
              "net.4.bias": 0.0004064634267706424,
              "net.6.weight": 0.0003772951604332775,
              "net.6.bias": 0.0013801195891574025,
              "net.8.weight": 0.0018201220082119107,
              "net.8.bias": 0.005403011571615934
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.552160863563768,
            "weight": 0.001,
            "weighted": 0.004552160863563768,
            "gradient_norm": 6.3422622291204,
            "weighted_gradient_norm": 0.0063422622291204,
            "gradient_norms": {
              "net.0.weight": 0.5111919641494751,
              "net.0.bias": 0.37814682722091675,
              "net.2.weight": 0.5315138697624207,
              "net.2.bias": 0.32635343074798584,
              "net.4.weight": 0.4328005015850067,
              "net.4.bias": 0.608671247959137,
              "net.6.weight": 0.8415669798851013,
              "net.6.bias": 2.2298521995544434,
              "net.8.weight": 3.3503646850585938,
              "net.8.bias": 4.686976432800293
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "weights": {
          "mse": 1.0,
          "semantic": 0.001
        },
        "initial_weights_sha256": "b0d9e9260631cbd794a820146282579f22b15905c9108420cc01f5260409569c",
        "epochs": 1,
        "steps": 60,
        "clean": {
          "correct": 54,
          "n": 60,
          "accuracy": 0.9,
          "mse": 9.266505173097054e-05,
          "psnr_db": 40.33084027475395,
          "motion_error": 3.42030262724317e-05
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 6,
            "n": 60,
            "accuracy": 0.1,
            "mse": 0.00014954556463635526,
            "psnr_db": 38.25226463157713,
            "motion_error": 0.00014117574246483855
          },
          "4": {
            "correct": 6,
            "n": 60,
            "accuracy": 0.1,
            "mse": 0.0003175647871103138,
            "psnr_db": 34.98167659933586,
            "motion_error": 0.0004600509157171473
          },
          "8": {
            "correct": 6,
            "n": 60,
            "accuracy": 0.1,
            "mse": 0.0009848552542583396,
            "psnr_db": 30.06627593762429,
            "motion_error": 0.0017248216434381902
          }
        },
        "weights_file": "796adb32a5e64efda264955204b3c717",
        "weights_sha256": "6b1413a8b5f449dee929e2fb7cd3bf62852cdf1681abe07d6d01c599b6fad01e"
      },
      "without_mse": {
        "initial_val_loss": 0.005029691544135372,
        "best_val_loss": 0.005029691544135372,
        "initial_components": {
          "mse": {
            "raw": 8.868586992321072e-05,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 0.00028195620219548674,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 0.00010801987809827551,
              "net.8.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.001,
            "weighted": 0.004735756386353751,
            "gradient_norm": 3.9730583982127383,
            "weighted_gradient_norm": 0.003973058398212739,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 1.9336949586868286,
              "net.8.bias": 3.4707372188568115
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 8.868586992321072e-05,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 0.00028195620219548674,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 0.00010801987809827551,
              "net.8.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.001,
            "weighted": 0.004735756386353751,
            "gradient_norm": 3.9730583401933552,
            "weighted_gradient_norm": 0.003973058340193355,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 1.933694839477539,
              "net.8.bias": 3.4707372188568115
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "weights": {
          "mse": 0.0,
          "semantic": 0.001
        },
        "initial_weights_sha256": "b0d9e9260631cbd794a820146282579f22b15905c9108420cc01f5260409569c",
        "epochs": 1,
        "steps": 60,
        "clean": {
          "correct": 54,
          "n": 60,
          "accuracy": 0.9,
          "mse": 0.0,
          "psnr_db": 120.0,
          "motion_error": 0.0
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 4,
            "n": 60,
            "accuracy": 0.06666666666666667,
            "mse": 5.8202256089619674e-05,
            "psnr_db": 42.35060180499903,
            "motion_error": 0.00010930807620752603
          },
          "4": {
            "correct": 3,
            "n": 60,
            "accuracy": 0.05,
            "mse": 0.00023168645469316592,
            "psnr_db": 36.35099356041582,
            "motion_error": 0.00043442190314332645
          },
          "8": {
            "correct": 8,
            "n": 60,
            "accuracy": 0.13333333333333333,
            "mse": 0.0009208205854520201,
            "psnr_db": 30.35824980377083,
            "motion_error": 0.0017236708741014202
          }
        },
        "weights_file": "1e6f5dc1341b412493c8bb52fce34c80",
        "weights_sha256": "b0d9e9260631cbd794a820146282579f22b15905c9108420cc01f5260409569c"
      },
      "without_semantic": {
        "initial_val_loss": 0.005029691544135372,
        "best_val_loss": 0.005029691544135372,
        "initial_components": {
          "mse": {
            "raw": 8.868586992321072e-05,
            "weight": 1.0,
            "weighted": 8.868586992321072e-05,
            "gradient_norm": 0.00028195620219548674,
            "weighted_gradient_norm": 0.00028195620219548674,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 0.00010801987809827551,
              "net.8.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 3.9730583982127383,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 1.9336949586868286,
              "net.8.bias": 3.4707372188568115
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 8.868586992321072e-05,
            "weight": 1.0,
            "weighted": 8.868586992321072e-05,
            "gradient_norm": 0.00028195620219548674,
            "weighted_gradient_norm": 0.00028195620219548674,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 0.00010801987809827551,
              "net.8.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 3.973058548468234,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0,
              "net.4.bias": 0.0,
              "net.6.weight": 0.0,
              "net.6.bias": 0.0,
              "net.8.weight": 1.933694839477539,
              "net.8.bias": 3.4707374572753906
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "weights": {
          "mse": 1.0,
          "semantic": 0.0
        },
        "initial_weights_sha256": "b0d9e9260631cbd794a820146282579f22b15905c9108420cc01f5260409569c",
        "epochs": 1,
        "steps": 60,
        "clean": {
          "correct": 54,
          "n": 60,
          "accuracy": 0.9,
          "mse": 0.0,
          "psnr_db": 120.0,
          "motion_error": 0.0
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 4,
            "n": 60,
            "accuracy": 0.06666666666666667,
            "mse": 5.8202256089619674e-05,
            "psnr_db": 42.35060180499903,
            "motion_error": 0.00010930807620752603
          },
          "4": {
            "correct": 3,
            "n": 60,
            "accuracy": 0.05,
            "mse": 0.00023168645469316592,
            "psnr_db": 36.35099356041582,
            "motion_error": 0.00043442190314332645
          },
          "8": {
            "correct": 8,
            "n": 60,
            "accuracy": 0.13333333333333333,
            "mse": 0.0009208205854520201,
            "psnr_db": 30.35824980377083,
            "motion_error": 0.0017236708741014202
          }
        },
        "weights_file": "53004fb49a794a31af317f108f491855",
        "weights_sha256": "b0d9e9260631cbd794a820146282579f22b15905c9108420cc01f5260409569c"
      }
    },
    "classifier_input_gradient_norm": 137.9320831298828,
    "classifier_second_derivative_finite": true,
    "temporal_context": "framewise; no temporal loss",
    "randomness": "deterministic inference; EOT 1; voting 1",
    "seed": 42
  },
  "weights_file": "e7a90faff98747e8a80587ed5bf620d6",
  "weights_sha256": "6b1413a8b5f449dee929e2fb7cd3bf62852cdf1681abe07d6d01c599b6fad01e",
  "seconds": 127.68799999999464,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\focused-smoke\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T16:47:54.043267+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
  "purifier_id": "2d1634b60bc84be3a443853f89c73fb7",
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
  "admission": "inconclusive",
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
    "class": "PlayingPiano",
    "confidence": 0.29164448380470276,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9994390606880188,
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
    "mse": 0.00092449935618788,
    "psnr_db": 30.340933869430433,
    "motion_error": 0.0015473272651433945
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 4.984000000004016,
  "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "purifier_weights_sha256": "6b1413a8b5f449dee929e2fb7cd3bf62852cdf1681abe07d6d01c599b6fad01e",
  "attack_success": false,
  "restored": false,
  "previews_file": "1fd88e9df89f434bbf23500226ae0fc6",
  "id": "f392f20d69da40bd9e12c964fd9ca060"
}
```
