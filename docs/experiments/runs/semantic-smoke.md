# semantic-smoke

Сгенерировано из `artifacts/semantic-smoke/*-run.json` и `artifacts/semantic-smoke/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## purifier-run

```json
{
  "created_at": "2026-12-06T16:30:52.750192+00:00",
  "type": "training",
  "model_id": "d62cb41002ca449197e8d65e7805c315",
  "status": "completed",
  "parameters": {
    "epochs": 1
  },
  "id": "ef3bc22316b74732ab0683c46d84f94f",
  "code_sha256": "00f65e82a593d0e9a3e365bb958102fc26021bf9cec55c58725c4da542ff8cab",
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
  "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
  "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "objective": {
    "weights": {
      "mse": 1.0,
      "semantic": 0.0001
    },
    "warmup_epochs": 0,
    "training_budgets": [
      0,
      2,
      4,
      8
    ],
    "adaptive_training": "alternate epochs after warmup; exact one-step FGSM",
    "selection": "common validation MSE + 0.0001 CE"
  },
  "classifier_weights_frozen": true,
  "initial_weights_sha256": "4d4706e18af455b601c9ae1a2f791d36822379a141965f55504ddbf878865e2f",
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
      "mse_improvement": true,
      "mse_ablation": true,
      "two_pixel_quality": true,
      "component_gradients": true,
      "input_gradients": true,
      "classifier_frozen": true
    },
    "loss": "MSE + semantic cross_entropy",
    "loss_weights": {
      "mse": 1.0,
      "semantic": 0.0001
    },
    "initial_val_loss": 0.00077176358764477,
    "best_val_loss": 0.0007621862666232452,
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
      "mse": 6.5877460580547146e-06,
      "psnr_db": 51.8126315019918,
      "motion_error": 2.676326948858332e-06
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
      "correct": 4,
      "n": 60,
      "accuracy": 0.06666666666666667,
      "mse": 0.0008728564328824481,
      "psnr_db": 30.590571830233433,
      "motion_error": 0.0016736263952528438
    },
    "ordinary_fgsm": {
      "2": {
        "baseline": {
          "correct": 4,
          "n": 60,
          "accuracy": 0.06666666666666667,
          "mse": 5.820243750349618e-05,
          "psnr_db": 42.35058826825182,
          "motion_error": 0.00010930846959430103
        },
        "previous": {
          "correct": 16,
          "n": 60,
          "accuracy": 0.26666666666666666,
          "mse": 0.00011488147574709729,
          "psnr_db": 39.397499941959204,
          "motion_error": 0.00018729734535251433
        },
        "full": {
          "correct": 4,
          "n": 60,
          "accuracy": 0.06666666666666667,
          "mse": 6.0783687270789714e-05,
          "psnr_db": 42.16212958208277,
          "motion_error": 0.00010789779771585018
        }
      },
      "4": {
        "baseline": {
          "correct": 3,
          "n": 60,
          "accuracy": 0.05,
          "mse": 0.00023168726669003565,
          "psnr_db": 36.35097833962347,
          "motion_error": 0.00043442292177739243
        },
        "previous": {
          "correct": 7,
          "n": 60,
          "accuracy": 0.11666666666666667,
          "mse": 0.00013791279828486344,
          "psnr_db": 38.60395429497936,
          "motion_error": 0.00023134143799931431
        },
        "full": {
          "correct": 2,
          "n": 60,
          "accuracy": 0.03333333333333333,
          "mse": 0.0002231189360221227,
          "psnr_db": 36.51463569738881,
          "motion_error": 0.00042229739289420347
        }
      },
      "8": {
        "baseline": {
          "correct": 8,
          "n": 60,
          "accuracy": 0.13333333333333333,
          "mse": 0.0009208237635903061,
          "psnr_db": 30.358234814471498,
          "motion_error": 0.0017236712854355573
        },
        "previous": {
          "correct": 2,
          "n": 60,
          "accuracy": 0.03333333333333333,
          "mse": 0.0002512110174090291,
          "psnr_db": 35.999613175820514,
          "motion_error": 0.0004441541503183544
        },
        "full": {
          "correct": 4,
          "n": 60,
          "accuracy": 0.06666666666666667,
          "mse": 0.0008728564328824481,
          "psnr_db": 30.590571830233433,
          "motion_error": 0.0016736263952528438
        }
      }
    },
    "ablations": {
      "full": {
        "initial_val_loss": 0.00077176358764477,
        "best_val_loss": 0.0007621862666232452,
        "initial_components": {
          "mse": {
            "raw": 0.0003081918626776315,
            "weight": 1.0,
            "weighted": 0.0003081918626776315,
            "gradient_norm": 0.0006012954211397657,
            "weighted_gradient_norm": 0.0006012954211397657,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0003875343536492437,
              "net.4.bias": 0.00045975352986715734
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.5482356521999465,
            "weight": 0.0001,
            "weighted": 0.00045482356521999465,
            "gradient_norm": 6.183466143452603,
            "weighted_gradient_norm": 0.0006183466143452603,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 4.568027496337891,
              "net.4.bias": 4.167538642883301
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 0.00030204656693513245,
            "weight": 1.0,
            "weighted": 0.00030204656693513245,
            "gradient_norm": 0.0009556975274187846,
            "weighted_gradient_norm": 0.0009556975274187846,
            "gradient_norms": {
              "net.0.weight": 3.652063605841249e-05,
              "net.0.bias": 0.0001064940879587084,
              "net.2.weight": 0.00018990201351698488,
              "net.2.bias": 0.00014297735469881445,
              "net.4.weight": 0.0001569724699947983,
              "net.4.bias": 0.0009052830282598734
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.509748413250782,
            "weight": 0.0001,
            "weighted": 0.0004509748413250782,
            "gradient_norm": 5.214736483063202,
            "weighted_gradient_norm": 0.0005214736483063202,
            "gradient_norms": {
              "net.0.weight": 0.061086297035217285,
              "net.0.bias": 0.08284006267786026,
              "net.2.weight": 0.2663908898830414,
              "net.2.bias": 0.16314031183719635,
              "net.4.weight": 0.8683838248252869,
              "net.4.bias": 5.131394863128662
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "weights": {
          "mse": 1.0,
          "semantic": 0.0001
        },
        "initial_weights_sha256": "4d4706e18af455b601c9ae1a2f791d36822379a141965f55504ddbf878865e2f",
        "epochs": 1,
        "steps": 30,
        "clean": {
          "correct": 54,
          "n": 60,
          "accuracy": 0.9,
          "mse": 6.5877460580547146e-06,
          "psnr_db": 51.8126315019918,
          "motion_error": 2.676326948858332e-06
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 4,
            "n": 60,
            "accuracy": 0.06666666666666667,
            "mse": 6.0783687270789714e-05,
            "psnr_db": 42.16212958208277,
            "motion_error": 0.00010789779771585018
          },
          "4": {
            "correct": 2,
            "n": 60,
            "accuracy": 0.03333333333333333,
            "mse": 0.0002231189360221227,
            "psnr_db": 36.51463569738881,
            "motion_error": 0.00042229739289420347
          },
          "8": {
            "correct": 4,
            "n": 60,
            "accuracy": 0.06666666666666667,
            "mse": 0.0008728564328824481,
            "psnr_db": 30.590571830233433,
            "motion_error": 0.0016736263952528438
          }
        },
        "weights_file": "2f57e8b97ffd491fb0a1b32330e49622",
        "weights_sha256": "ad959ca8a2b1c4d4d1b9f8d83434ebd07d5455eb492a76c19b12586ad64f1e38"
      },
      "without_mse": {
        "initial_val_loss": 0.00077176358764477,
        "best_val_loss": 0.00077176358764477,
        "initial_components": {
          "mse": {
            "raw": 0.0003081918626776315,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 0.0006012954211397657,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0003875343536492437,
              "net.4.bias": 0.00045975352986715734
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.5482356521999465,
            "weight": 0.0001,
            "weighted": 0.00045482356521999465,
            "gradient_norm": 6.183466112568995,
            "weighted_gradient_norm": 0.0006183466112568996,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 4.568027019500732,
              "net.4.bias": 4.167539119720459
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 0.0003081918626776315,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 0.0006012954211397657,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0003875343536492437,
              "net.4.bias": 0.00045975352986715734
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.5482356521999465,
            "weight": 0.0001,
            "weighted": 0.00045482356521999465,
            "gradient_norm": 6.183466112568995,
            "weighted_gradient_norm": 0.0006183466112568996,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 4.568027019500732,
              "net.4.bias": 4.167539119720459
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "weights": {
          "mse": 0.0,
          "semantic": 0.0001
        },
        "initial_weights_sha256": "4d4706e18af455b601c9ae1a2f791d36822379a141965f55504ddbf878865e2f",
        "epochs": 1,
        "steps": 30,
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
            "mse": 5.8202438958687706e-05,
            "psnr_db": 42.35058815966846,
            "motion_error": 0.00010930846862417335
          },
          "4": {
            "correct": 3,
            "n": 60,
            "accuracy": 0.05,
            "mse": 0.0002316872598991419,
            "psnr_db": 36.3509784669178,
            "motion_error": 0.00043442292565790315
          },
          "8": {
            "correct": 8,
            "n": 60,
            "accuracy": 0.13333333333333333,
            "mse": 0.0009208237868733704,
            "psnr_db": 30.358234704659974,
            "motion_error": 0.0017236712466304502
          }
        },
        "weights_file": "6e0ab6a98e1e485983d62fc8c3b007ca",
        "weights_sha256": "4d4706e18af455b601c9ae1a2f791d36822379a141965f55504ddbf878865e2f"
      },
      "without_semantic": {
        "initial_val_loss": 0.00077176358764477,
        "best_val_loss": 0.0007597630818109065,
        "initial_components": {
          "mse": {
            "raw": 0.0003081918626776315,
            "weight": 1.0,
            "weighted": 0.0003081918626776315,
            "gradient_norm": 0.0006012954211397657,
            "weighted_gradient_norm": 0.0006012954211397657,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.0003875343536492437,
              "net.4.bias": 0.00045975352986715734
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.5482356521999465,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 6.183466112568995,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 4.568027019500732,
              "net.4.bias": 4.167539119720459
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 0.00029780341411651535,
            "weight": 1.0,
            "weighted": 0.00029780341411651535,
            "gradient_norm": 0.0010299763576865361,
            "weighted_gradient_norm": 0.0010299763576865361,
            "gradient_norms": {
              "net.0.weight": 3.2114447094500065e-05,
              "net.0.bias": 3.611851570894942e-05,
              "net.2.weight": 0.00014869221195112914,
              "net.2.bias": 7.786845526425168e-05,
              "net.4.weight": 0.0003463421599008143,
              "net.4.bias": 0.0009541434119455516
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.521920643909834,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 5.30629600871148,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.08480915427207947,
              "net.0.bias": 0.09505926817655563,
              "net.2.weight": 0.3256627321243286,
              "net.2.bias": 0.11374043673276901,
              "net.4.weight": 1.7782536745071411,
              "net.4.bias": 4.985917091369629
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "weights": {
          "mse": 1.0,
          "semantic": 0.0
        },
        "initial_weights_sha256": "4d4706e18af455b601c9ae1a2f791d36822379a141965f55504ddbf878865e2f",
        "epochs": 1,
        "steps": 30,
        "clean": {
          "correct": 54,
          "n": 60,
          "accuracy": 0.9,
          "mse": 4.225298577390883e-06,
          "psnr_db": 53.74142596552954,
          "motion_error": 1.9854687745161454e-06
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 4,
            "n": 60,
            "accuracy": 0.06666666666666667,
            "mse": 5.796619443572126e-05,
            "psnr_db": 42.36825210752531,
            "motion_error": 0.00010618113204448794
          },
          "4": {
            "correct": 2,
            "n": 60,
            "accuracy": 0.03333333333333333,
            "mse": 0.00021895369767056157,
            "psnr_db": 36.596477160833615,
            "motion_error": 0.0004176526408021649
          },
          "8": {
            "correct": 5,
            "n": 60,
            "accuracy": 0.08333333333333333,
            "mse": 0.000870710836413006,
            "psnr_db": 30.60126050504213,
            "motion_error": 0.001663242691817383
          }
        },
        "weights_file": "c651cf14aad547cdb24170bc3eb5945c",
        "weights_sha256": "a81aec0e32d3deb625fb5d6d28c31079ca0bb13a5d67e91e4e8b03f7ebe27ae5"
      }
    },
    "classifier_input_gradient_norm": 124.1989974975586,
    "classifier_second_derivative_finite": true,
    "temporal_context": "framewise; no temporal loss",
    "randomness": "deterministic inference; EOT 1; voting 1",
    "seed": 42
  },
  "weights_file": "47fec12bc0bd4fdd9049797710cb63ed",
  "weights_sha256": "ad959ca8a2b1c4d4d1b9f8d83434ebd07d5455eb492a76c19b12586ad64f1e38",
  "seconds": 85.5940000000046,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\semantic-smoke\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T16:32:24.294073+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
  "purifier_id": "d62cb41002ca449197e8d65e7805c315",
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
    "confidence": 0.2560979425907135,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9994939565658569,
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
    "mse": 0.0007539928192272782,
    "psnr_db": 31.22632790184362,
    "motion_error": 0.0014611835358664393
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 3.686999999998079,
  "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "purifier_weights_sha256": "ad959ca8a2b1c4d4d1b9f8d83434ebd07d5455eb492a76c19b12586ad64f1e38",
  "attack_success": false,
  "restored": false,
  "previews_file": "ca74ebca6bad466e8d6c1c9183d29a86",
  "id": "b89165fa58a44c2793721f526e79bfaf"
}
```
