# semantic

Сгенерировано из `artifacts/semantic/*-run.json` и `artifacts/semantic/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## purifier-run

```json
{
  "created_at": "2026-12-06T16:32:26.252715+00:00",
  "type": "training",
  "model_id": "e1bad28d1a984bf0914fa05be4851200",
  "status": "completed",
  "parameters": {
    "epochs": 20
  },
  "id": "4c143f32be4a4453ba41ee13cf7e6e39",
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
    "epochs": 20,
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
    "warmup_epochs": 2,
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
      "clean_preserved": true,
      "two_pixel_accuracy": false,
      "mse_improvement": true,
      "mse_ablation": true,
      "two_pixel_quality": false,
      "component_gradients": true,
      "input_gradients": true,
      "classifier_frozen": true
    },
    "loss": "MSE + semantic cross_entropy",
    "loss_weights": {
      "mse": 1.0,
      "semantic": 0.0001
    },
    "initial_val_loss": 0.000771763534397954,
    "best_val_loss": 0.0005712911987638411,
    "all_finite": true,
    "clean": {
      "correct": 54,
      "n": 60,
      "accuracy": 0.9
    },
    "clean_purified": {
      "correct": 55,
      "n": 60,
      "accuracy": 0.9166666666666666,
      "mse": 9.479725170725335e-05,
      "psnr_db": 40.232042532281355,
      "motion_error": 0.00014534442210181926
    },
    "attacked_baseline": {
      "correct": 8,
      "n": 60,
      "accuracy": 0.13333333333333333,
      "mse": 0.0009208237635903061,
      "psnr_db": 30.358234814471498,
      "motion_error": 0.0017236711146930853
    },
    "purified": {
      "correct": 8,
      "n": 60,
      "accuracy": 0.13333333333333333,
      "mse": 0.0004270429684159656,
      "psnr_db": 33.69528424724155,
      "motion_error": 0.0007729334097045164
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
          "correct": 4,
          "n": 60,
          "accuracy": 0.06666666666666667,
          "mse": 6.0783687270789714e-05,
          "psnr_db": 42.16212958208277,
          "motion_error": 0.00010789779771585018
        },
        "full": {
          "correct": 13,
          "n": 60,
          "accuracy": 0.21666666666666667,
          "mse": 0.00011431972476808976,
          "psnr_db": 39.418788298070425,
          "motion_error": 0.00018280391765680785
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
          "correct": 2,
          "n": 60,
          "accuracy": 0.03333333333333333,
          "mse": 0.0002231189360221227,
          "psnr_db": 36.51463569738881,
          "motion_error": 0.00042229739289420347
        },
        "full": {
          "correct": 7,
          "n": 60,
          "accuracy": 0.11666666666666667,
          "mse": 0.00017322973484018195,
          "psnr_db": 37.61377559381991,
          "motion_error": 0.0002954919502371922
        }
      },
      "8": {
        "baseline": {
          "correct": 8,
          "n": 60,
          "accuracy": 0.13333333333333333,
          "mse": 0.0009208237635903061,
          "psnr_db": 30.358234814471498,
          "motion_error": 0.0017236711146930853
        },
        "previous": {
          "correct": 4,
          "n": 60,
          "accuracy": 0.06666666666666667,
          "mse": 0.0008728564367629588,
          "psnr_db": 30.590571810925738,
          "motion_error": 0.0016736262400324146
        },
        "full": {
          "correct": 8,
          "n": 60,
          "accuracy": 0.13333333333333333,
          "mse": 0.0004270429684159656,
          "psnr_db": 33.69528424724155,
          "motion_error": 0.0007729334097045164
        }
      }
    },
    "ablations": {
      "full": {
        "initial_val_loss": 0.000771763534397954,
        "best_val_loss": 0.0005712911987638411,
        "initial_components": {
          "mse": {
            "raw": 0.0003081918626776315,
            "weight": 1.0,
            "weighted": 0.0003081918626776315,
            "gradient_norm": 0.0006012977631603449,
            "weighted_gradient_norm": 0.0006012977631603449,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.00038753560511395335,
              "net.4.bias": 0.00045975553803145885
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.548229953995906,
            "weight": 0.0001,
            "weighted": 0.0004548229953995907,
            "gradient_norm": 6.187446753481997,
            "weighted_gradient_norm": 0.0006187446753481997,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 4.5692901611328125,
              "net.4.bias": 4.172060012817383
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 0.00021133539485163055,
            "weight": 1.0,
            "weighted": 0.00021133539485163055,
            "gradient_norm": 0.0030558797866027548,
            "weighted_gradient_norm": 0.0030558797866027548,
            "gradient_norms": {
              "net.0.weight": 0.0011601182632148266,
              "net.0.bias": 0.0005373770836740732,
              "net.2.weight": 0.0006877270643599331,
              "net.2.bias": 0.0004182051052339375,
              "net.4.weight": 0.0013562369858846068,
              "net.4.bias": 0.0022839680314064026
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 3.4528099667280916,
            "weight": 0.0001,
            "weighted": 0.00034528099667280917,
            "gradient_norm": 18.12221151440363,
            "weighted_gradient_norm": 0.0018122211514403632,
            "gradient_norms": {
              "net.0.weight": 11.634329795837402,
              "net.0.bias": 6.472343921661377,
              "net.2.weight": 7.1057515144348145,
              "net.2.bias": 4.746793270111084,
              "net.4.weight": 6.588687419891357,
              "net.4.bias": 5.893312454223633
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
        "epochs": 20,
        "steps": 600,
        "clean": {
          "correct": 55,
          "n": 60,
          "accuracy": 0.9166666666666666,
          "mse": 9.479725170725335e-05,
          "psnr_db": 40.232042532281355,
          "motion_error": 0.00014534442210181926
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 13,
            "n": 60,
            "accuracy": 0.21666666666666667,
            "mse": 0.00011431972476808976,
            "psnr_db": 39.418788298070425,
            "motion_error": 0.00018280391765680785
          },
          "4": {
            "correct": 7,
            "n": 60,
            "accuracy": 0.11666666666666667,
            "mse": 0.00017322973484018195,
            "psnr_db": 37.61377559381991,
            "motion_error": 0.0002954919502371922
          },
          "8": {
            "correct": 8,
            "n": 60,
            "accuracy": 0.13333333333333333,
            "mse": 0.0004270429684159656,
            "psnr_db": 33.69528424724155,
            "motion_error": 0.0007729334097045164
          }
        },
        "weights_file": "079b2667710c4042a5be7d28e470d785",
        "weights_sha256": "58f1143a79342eb42865f8770b9a9da2af088367790c3c0bfbdea656ac93ccbf"
      },
      "without_mse": {
        "initial_val_loss": 0.000771763534397954,
        "best_val_loss": 0.000771763534397954,
        "initial_components": {
          "mse": {
            "raw": 0.0003081918626776315,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 0.0006012977631603449,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.00038753560511395335,
              "net.4.bias": 0.00045975553803145885
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.548229953995906,
            "weight": 0.0001,
            "weighted": 0.0004548229953995907,
            "gradient_norm": 6.187446431961141,
            "weighted_gradient_norm": 0.0006187446431961142,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 4.5692901611328125,
              "net.4.bias": 4.172059535980225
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
            "gradient_norm": 0.0006012977631603449,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.00038753560511395335,
              "net.4.bias": 0.00045975553803145885
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.548229953995906,
            "weight": 0.0001,
            "weighted": 0.0004548229953995907,
            "gradient_norm": 6.187446431961141,
            "weighted_gradient_norm": 0.0006187446431961142,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 4.5692901611328125,
              "net.4.bias": 4.172059535980225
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
        "epochs": 20,
        "steps": 600,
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
            "motion_error": 0.0017236710836489996
          }
        },
        "weights_file": "ba1b59459556428baf37c2a1adf15975",
        "weights_sha256": "4d4706e18af455b601c9ae1a2f791d36822379a141965f55504ddbf878865e2f"
      },
      "without_semantic": {
        "initial_val_loss": 0.000771763534397954,
        "best_val_loss": 0.0006231063510289824,
        "initial_components": {
          "mse": {
            "raw": 0.0003081918626776315,
            "weight": 1.0,
            "weighted": 0.0003081918626776315,
            "gradient_norm": 0.0006012977631603449,
            "weighted_gradient_norm": 0.0006012977631603449,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 0.00038753560511395335,
              "net.4.bias": 0.00045975553803145885
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.548229953995906,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 6.187446753481997,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 0.0,
              "net.0.bias": 0.0,
              "net.2.weight": 0.0,
              "net.2.bias": 0.0,
              "net.4.weight": 4.5692901611328125,
              "net.4.bias": 4.172060012817383
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 0.0001593997303643846,
            "weight": 1.0,
            "weighted": 0.0001593997303643846,
            "gradient_norm": 0.0026863515448831243,
            "weighted_gradient_norm": 0.0026863515448831243,
            "gradient_norms": {
              "net.0.weight": 0.00024006774765439332,
              "net.0.bias": 0.0001106983982026577,
              "net.2.weight": 0.000278965278994292,
              "net.2.bias": 0.00018469621136318892,
              "net.4.weight": 0.001282316050492227,
              "net.4.bias": 0.0023217082489281893
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.430258215591312,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 7.413262282947962,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "net.0.weight": 4.035286903381348,
              "net.0.bias": 1.9260916709899902,
              "net.2.weight": 2.7507171630859375,
              "net.2.bias": 1.723480463027954,
              "net.4.weight": 3.5202858448028564,
              "net.4.bias": 3.4689834117889404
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
        "epochs": 20,
        "steps": 600,
        "clean": {
          "correct": 55,
          "n": 60,
          "accuracy": 0.9166666666666666,
          "mse": 4.6302683161532815e-05,
          "psnr_db": 43.3439384162818,
          "motion_error": 6.729422905967415e-05
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 8,
            "n": 60,
            "accuracy": 0.13333333333333333,
            "mse": 6.529532984131948e-05,
            "psnr_db": 41.85117879929762,
            "motion_error": 0.00010349364262462283
          },
          "4": {
            "correct": 2,
            "n": 60,
            "accuracy": 0.03333333333333333,
            "mse": 0.0001232475425543574,
            "psnr_db": 39.09221731407504,
            "motion_error": 0.0002136918337782845
          },
          "8": {
            "correct": 2,
            "n": 60,
            "accuracy": 0.03333333333333333,
            "mse": 0.00038224130985327066,
            "psnr_db": 34.176623793640985,
            "motion_error": 0.0006997050678667923
          }
        },
        "weights_file": "bbde6b071cba4a65af080c9016cfaa6f",
        "weights_sha256": "10ae73dd497f4dc087eb518f462b00122bba6bea879a51f1ac085a1af1daf3cb"
      }
    },
    "classifier_input_gradient_norm": 89.84860229492188,
    "classifier_second_derivative_finite": true,
    "temporal_context": "framewise; no temporal loss",
    "randomness": "deterministic inference; EOT 1; voting 1",
    "seed": 42
  },
  "weights_file": "e2c866b6f3804f9bb822f0349b159441",
  "weights_sha256": "58f1143a79342eb42865f8770b9a9da2af088367790c3c0bfbdea656ac93ccbf",
  "seconds": 374.5939999999973,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\semantic\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T16:38:46.433019+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
  "purifier_id": "e1bad28d1a984bf0914fa05be4851200",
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
    "confidence": 0.4541718661785126,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9995645880699158,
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
    "mse": 0.0005069270264357328,
    "psnr_db": 32.950545540734765,
    "motion_error": 0.0009420678834430873
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 4.734000000004016,
  "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "purifier_weights_sha256": "58f1143a79342eb42865f8770b9a9da2af088367790c3c0bfbdea656ac93ccbf",
  "attack_success": false,
  "restored": false,
  "previews_file": "f18449bf158740788ba62b7cd4eb8f4e",
  "id": "5ac97131034448a6829dc664daf3d77b"
}
```
