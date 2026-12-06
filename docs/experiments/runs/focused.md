# focused

Сгенерировано из `artifacts/focused/*-run.json` и `artifacts/focused/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## purifier-run

```json
{
  "created_at": "2026-12-06T16:47:55.881390+00:00",
  "type": "training",
  "model_id": "f66d7154469b4e64aaf7e492cf583141",
  "status": "completed",
  "parameters": {
    "epochs": 20
  },
  "id": "1d832e0cba354da1a0cb543b5c3a7d85",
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
    "warmup_epochs": 2,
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
  "epoch": 20,
  "diagnostic_stage": "without_semantic",
  "ablation_progress": {
    "variant": "without_semantic",
    "epoch": 20,
    "total": 20
  },
  "diagnostics": {
    "decision": "inconclusive",
    "checks": {
      "classifier": true,
      "clean_preserved": false,
      "two_pixel_accuracy": false,
      "mse_improvement": false,
      "mse_ablation": false,
      "two_pixel_quality": false,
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
    "best_val_loss": 0.0024826718305771163,
    "all_finite": true,
    "clean": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9
    },
    "clean_purified": {
      "correct": 52,
      "n": 60,
      "accuracy": 0.8666666666666667,
      "mse": 0.0003881160383267949,
      "psnr_db": 34.11038410305831,
      "motion_error": 0.0005925668354999895
    },
    "attacked_baseline": {
      "correct": 8,
      "n": 60,
      "accuracy": 0.13333333333333333,
      "mse": 0.000920820573810488,
      "psnr_db": 30.358249858676785,
      "motion_error": 0.0017236707382835448
    },
    "purified": {
      "correct": 12,
      "n": 60,
      "accuracy": 0.2,
      "mse": 0.0014914125281696518,
      "psnr_db": 28.264022130677517,
      "motion_error": 0.0026778242938841385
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
          "correct": 26,
          "n": 60,
          "accuracy": 0.43333333333333335,
          "mse": 0.0004877693582481394,
          "psnr_db": 33.11785485616653,
          "motion_error": 0.0007848387496778742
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
          "correct": 17,
          "n": 60,
          "accuracy": 0.2833333333333333,
          "mse": 0.0007382193231023848,
          "psnr_db": 31.31814591209032,
          "motion_error": 0.001255371910519898
        }
      },
      "8": {
        "baseline": {
          "correct": 8,
          "n": 60,
          "accuracy": 0.13333333333333333,
          "mse": 0.000920820573810488,
          "psnr_db": 30.358249858676785,
          "motion_error": 0.0017236707382835448
        },
        "previous": {
          "correct": 2,
          "n": 60,
          "accuracy": 0.03333333333333333,
          "mse": 0.0002512186741417584,
          "psnr_db": 35.99948080797563,
          "motion_error": 0.0004441566129874749
        },
        "full": {
          "correct": 12,
          "n": 60,
          "accuracy": 0.2,
          "mse": 0.0014914125281696518,
          "psnr_db": 28.264022130677517,
          "motion_error": 0.0026778242938841385
        }
      }
    },
    "ablations": {
      "full": {
        "initial_val_loss": 0.005029691544135372,
        "best_val_loss": 0.0024826718305771163,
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
            "gradient_norm": 3.9730581319184806,
            "weighted_gradient_norm": 0.00397305813191848,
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
              "net.8.bias": 3.4707369804382324
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 0.000532616129203234,
            "weight": 1.0,
            "weighted": 0.000532616129203234,
            "gradient_norm": 0.00848186902195657,
            "weighted_gradient_norm": 0.00848186902195657,
            "gradient_norms": {
              "net.0.weight": 0.001472740201279521,
              "net.0.bias": 0.0009318296797573566,
              "net.2.weight": 0.0010152205359190702,
              "net.2.bias": 0.0007789600640535355,
              "net.4.weight": 0.002039247192442417,
              "net.4.bias": 0.002704406389966607,
              "net.6.weight": 0.004235337488353252,
              "net.6.bias": 0.0029053210746496916,
              "net.8.weight": 0.003099303925409913,
              "net.8.bias": 0.004450885113328695
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 1.404720554267988,
            "weight": 0.001,
            "weighted": 0.001404720554267988,
            "gradient_norm": 11.77032112764703,
            "weighted_gradient_norm": 0.01177032112764703,
            "gradient_norms": {
              "net.0.weight": 2.672492027282715,
              "net.0.bias": 1.4450831413269043,
              "net.2.weight": 1.8376729488372803,
              "net.2.bias": 1.1744730472564697,
              "net.4.weight": 3.114072322845459,
              "net.4.bias": 4.303555011749268,
              "net.6.weight": 6.345045566558838,
              "net.6.bias": 4.4586873054504395,
              "net.8.weight": 5.163619518280029,
              "net.8.bias": 3.0875649452209473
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
        "epochs": 20,
        "steps": 1200,
        "clean": {
          "correct": 52,
          "n": 60,
          "accuracy": 0.8666666666666667,
          "mse": 0.0003881160383267949,
          "psnr_db": 34.11038410305831,
          "motion_error": 0.0005925668354999895
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 26,
            "n": 60,
            "accuracy": 0.43333333333333335,
            "mse": 0.0004877693582481394,
            "psnr_db": 33.11785485616653,
            "motion_error": 0.0007848387496778742
          },
          "4": {
            "correct": 17,
            "n": 60,
            "accuracy": 0.2833333333333333,
            "mse": 0.0007382193231023848,
            "psnr_db": 31.31814591209032,
            "motion_error": 0.001255371910519898
          },
          "8": {
            "correct": 12,
            "n": 60,
            "accuracy": 0.2,
            "mse": 0.0014914125281696518,
            "psnr_db": 28.264022130677517,
            "motion_error": 0.0026778242938841385
          }
        },
        "weights_file": "b7b10e8b85854a0baf65294f82eb4cd9",
        "weights_sha256": "4fc2516ae03c7c52ed817f383f3a202766526f138ea777c1e0dc185b790212b2"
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
            "gradient_norm": 3.973058606487614,
            "weighted_gradient_norm": 0.003973058606487614,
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
              "net.8.bias": 3.4707374572753906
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
        "weights": {
          "mse": 0.0,
          "semantic": 0.001
        },
        "initial_weights_sha256": "b0d9e9260631cbd794a820146282579f22b15905c9108420cc01f5260409569c",
        "epochs": 20,
        "steps": 1200,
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
            "mse": 0.0009208205796312541,
            "psnr_db": 30.35824983122381,
            "motion_error": 0.001723670707239459
          }
        },
        "weights_file": "8d8eb8337dbb426e85ed3798ba6ddcf1",
        "weights_sha256": "b0d9e9260631cbd794a820146282579f22b15905c9108420cc01f5260409569c"
      },
      "without_semantic": {
        "initial_val_loss": 0.005029691544135372,
        "best_val_loss": 0.0050044013461918715,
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
            "gradient_norm": 3.9730588147624926,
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
              "net.8.bias": 3.4707376956939697
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 8.605975492379516e-05,
            "weight": 1.0,
            "weighted": 8.605975492379516e-05,
            "gradient_norm": 0.00011139832628369613,
            "weighted_gradient_norm": 0.00011139832628369613,
            "gradient_norms": {
              "net.0.weight": 3.870998455113295e-07,
              "net.0.bias": 3.420320126679144e-06,
              "net.2.weight": 1.6540734577574767e-06,
              "net.2.bias": 1.1315715937598725e-06,
              "net.4.weight": 1.6056690128607443e-06,
              "net.4.bias": 1.2829348179366207e-06,
              "net.6.weight": 4.169128260400612e-06,
              "net.6.bias": 4.557244210445788e-06,
              "net.8.weight": 6.341916559904348e-06,
              "net.8.bias": 0.00011095552326878533
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.683272482543544,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 4.162691427559873,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.005968743935227394,
              "net.0.bias": 0.04364263266324997,
              "net.2.weight": 0.018879739567637444,
              "net.2.bias": 0.012620336376130581,
              "net.4.weight": 0.0321526937186718,
              "net.4.bias": 0.02296578325331211,
              "net.6.weight": 0.08176103234291077,
              "net.6.bias": 0.10299794375896454,
              "net.8.weight": 0.1493353247642517,
              "net.8.bias": 4.157449722290039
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
        "epochs": 20,
        "steps": 1200,
        "clean": {
          "correct": 54,
          "n": 60,
          "accuracy": 0.9,
          "mse": 1.0101683761476465e-06,
          "psnr_db": 59.95606231428052,
          "motion_error": 7.757501331343934e-07
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 4,
            "n": 60,
            "accuracy": 0.06666666666666667,
            "mse": 5.579438281226127e-05,
            "psnr_db": 42.53409522145496,
            "motion_error": 0.00010688125160716785
          },
          "4": {
            "correct": 2,
            "n": 60,
            "accuracy": 0.03333333333333333,
            "mse": 0.0002198005371610634,
            "psnr_db": 36.57971250557657,
            "motion_error": 0.0004240331434023877
          },
          "8": {
            "correct": 5,
            "n": 60,
            "accuracy": 0.08333333333333333,
            "mse": 0.0008901891220981876,
            "psnr_db": 30.505177169975497,
            "motion_error": 0.0016993051550040642
          }
        },
        "weights_file": "78b38f4f320e464cbe7dc2785f6c2c7e",
        "weights_sha256": "f36450b6ba9efa8c6007603cada0cdc7a562abd6a449534e9399dcc3bfdc75d3"
      }
    },
    "classifier_input_gradient_norm": 177.25547790527344,
    "classifier_second_derivative_finite": true,
    "temporal_context": "framewise; no temporal loss",
    "randomness": "deterministic inference; EOT 1; voting 1",
    "seed": 42
  },
  "weights_file": "d4b0124863c34d4bb3da7d6a1601ea4c",
  "weights_sha256": "4fc2516ae03c7c52ed817f383f3a202766526f138ea777c1e0dc185b790212b2",
  "seconds": 1761.313000000002,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\focused\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T17:17:26.569569+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
  "purifier_id": "f66d7154469b4e64aaf7e492cf583141",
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
    "class": "BasketballDunk",
    "confidence": 0.49193739891052246,
    "correct": true
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9989783763885498,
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
    "correct": 1,
    "n": 1,
    "accuracy": 1.0,
    "mse": 0.0013480421621352434,
    "psnr_db": 28.702965243464487,
    "motion_error": 0.0024931945372372866
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 7.76600000000326,
  "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "purifier_weights_sha256": "4fc2516ae03c7c52ed817f383f3a202766526f138ea777c1e0dc185b790212b2",
  "attack_success": false,
  "restored": false,
  "previews_file": "407d429e7a4e466e8cf0c93b6bacb07c",
  "id": "65830e2bdf5644d5aafbf43463bb4291"
}
```
