# unet-smoke

Сгенерировано из `artifacts/unet-smoke/*-run.json` и `artifacts/unet-smoke/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## purifier-run

```json
{
  "created_at": "2026-12-06T17:17:41.791936+00:00",
  "type": "training",
  "model_id": "24f7473907a140f79edbcbb0bfdb2e2d",
  "status": "completed",
  "parameters": {
    "epochs": 1
  },
  "id": "84955852adea46eabdebe833656117d8",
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
    "warmup_epochs": 0,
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
      "mse_component_effect": false,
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
    "initial_val_loss": 0.005029690141439399,
    "best_val_loss": 0.004904297324948614,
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
      "mse": 0.00012050005607306957,
      "psnr_db": 39.19012750996009,
      "motion_error": 4.581408221611127e-05
    },
    "primary_epsilon": 0.00784313725490196,
    "attacked_baseline": {
      "correct": 4,
      "n": 60,
      "accuracy": 0.06666666666666667,
      "mse": 5.820225560455583e-05,
      "psnr_db": 42.350601841193594,
      "motion_error": 0.00010930806650624922
    },
    "purified": {
      "correct": 7,
      "n": 60,
      "accuracy": 0.11666666666666667,
      "mse": 0.00018050847672081242,
      "psnr_db": 37.43502398707727,
      "motion_error": 0.0001532495041222622
    },
    "ordinary_fgsm": {
      "2": {
        "baseline": {
          "correct": 4,
          "n": 60,
          "accuracy": 0.06666666666666667,
          "mse": 5.820225560455583e-05,
          "psnr_db": 42.350601841193594,
          "motion_error": 0.00010930806650624922
        },
        "previous": {
          "correct": 16,
          "n": 60,
          "accuracy": 0.26666666666666666,
          "mse": 0.00011488217799827301,
          "psnr_db": 39.397473394347735,
          "motion_error": 0.00018729802541201935
        },
        "full": {
          "correct": 7,
          "n": 60,
          "accuracy": 0.11666666666666667,
          "mse": 0.00018050847672081242,
          "psnr_db": 37.43502398707727,
          "motion_error": 0.0001532495041222622
        }
      },
      "4": {
        "baseline": {
          "correct": 3,
          "n": 60,
          "accuracy": 0.05,
          "mse": 0.00023168645711848512,
          "psnr_db": 36.3509935149534,
          "motion_error": 0.0004344219370977953
        },
        "previous": {
          "correct": 7,
          "n": 60,
          "accuracy": 0.11666666666666667,
          "mse": 0.00013791476230835543,
          "psnr_db": 38.60389244731171,
          "motion_error": 0.00023134240424648548
        },
        "full": {
          "correct": 6,
          "n": 60,
          "accuracy": 0.1,
          "mse": 0.0003520487623366838,
          "psnr_db": 34.53397178149571,
          "motion_error": 0.00047288371230630824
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
          "correct": 7,
          "n": 60,
          "accuracy": 0.11666666666666667,
          "mse": 0.0010272062305981915,
          "psnr_db": 29.88342355020737,
          "motion_error": 0.0017400763308008512
        }
      }
    },
    "ablations": {
      "full": {
        "initial_val_loss": 0.005029690141439399,
        "best_val_loss": 0.004904297324948614,
        "selected_epoch": 1,
        "initial_components": {
          "mse": {
            "raw": 8.868586992321072e-05,
            "weight": 1.0,
            "weighted": 8.868586992321072e-05,
            "gradient_norm": 0.00028164459182032924,
            "weighted_gradient_norm": 0.00028164459182032924,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 0.00010720387217588723,
              "output.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.001,
            "weighted": 0.004735756386353751,
            "gradient_norm": 3.789318189424791,
            "weighted_gradient_norm": 0.0037893181894247912,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 1.5208266973495483,
              "output.bias": 3.4707374572753906
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "validation_components": {
          "mse": {
            "raw": 0.00020827377884415906,
            "weight": 1.0,
            "weighted": 0.00020827377884415906,
            "gradient_norm": 0.006160643528202354,
            "weighted_gradient_norm": 0.006160643528202354,
            "gradient_norms": {
              "encoder1.0.weight": 0.00014586429460905492,
              "encoder1.0.bias": 0.00013726187171414495,
              "encoder1.2.weight": 0.0002949714253190905,
              "encoder1.2.bias": 0.00015126126527320594,
              "encoder2.0.weight": 2.2903905119164847e-06,
              "encoder2.0.bias": 1.207246896228753e-06,
              "encoder2.2.weight": 1.4643184158558142e-06,
              "encoder2.2.bias": 1.5600721781083848e-06,
              "context.0.weight": 1.1605415295434796e-07,
              "context.0.bias": 4.4050753444935253e-07,
              "context.2.weight": 4.630280727724312e-07,
              "context.2.bias": 1.09238430923142e-06,
              "decoder2.0.weight": 2.755102741502924e-06,
              "decoder2.0.bias": 4.19978869103943e-06,
              "decoder2.2.weight": 1.1591697330004536e-05,
              "decoder2.2.bias": 4.102218372281641e-05,
              "decoder1.0.weight": 0.00044241620344109833,
              "decoder1.0.bias": 0.00023211220104712993,
              "decoder1.2.weight": 0.0007130117155611515,
              "decoder1.2.bias": 0.0012707281857728958,
              "output.weight": 0.0029988542664796114,
              "output.bias": 0.00514157535508275
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.500191303282918,
            "weight": 0.001,
            "weighted": 0.004500191303282918,
            "gradient_norm": 7.266829473844965,
            "weighted_gradient_norm": 0.007266829473844965,
            "gradient_norms": {
              "encoder1.0.weight": 0.5233773589134216,
              "encoder1.0.bias": 0.3660948872566223,
              "encoder1.2.weight": 0.8016170859336853,
              "encoder1.2.bias": 0.40518859028816223,
              "encoder2.0.weight": 0.00389513885602355,
              "encoder2.0.bias": 0.001939490670338273,
              "encoder2.2.weight": 0.0028082316275686026,
              "encoder2.2.bias": 0.0037663148250430822,
              "context.0.weight": 0.0004952824674546719,
              "context.0.bias": 0.0012014454696327448,
              "context.2.weight": 0.0009646145044825971,
              "context.2.bias": 0.0021998935844749212,
              "decoder2.0.weight": 0.005972363520413637,
              "decoder2.0.bias": 0.00878691952675581,
              "decoder2.2.weight": 0.02706725522875786,
              "decoder2.2.bias": 0.0929914340376854,
              "decoder1.0.weight": 0.839210033416748,
              "decoder1.0.bias": 0.48845118284225464,
              "decoder1.2.weight": 1.370566725730896,
              "decoder1.2.bias": 2.2110371589660645,
              "output.weight": 4.7842793464660645,
              "output.bias": 4.580745220184326
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "weights": {
          "mse": 1.0,
          "semantic": 0.001
        },
        "initial_weights_sha256": "7a5b417bfa62043569e4f2270336d2d61663d894fcdb74232cfa0a2f22eff448",
        "epochs": 1,
        "steps": 60,
        "clean": {
          "correct": 54,
          "n": 60,
          "accuracy": 0.9,
          "mse": 0.00012050005607306957,
          "psnr_db": 39.19012750996009,
          "motion_error": 4.581408221611127e-05
        },
        "ordinary_fgsm": {
          "2": {
            "correct": 7,
            "n": 60,
            "accuracy": 0.11666666666666667,
            "mse": 0.00018050847672081242,
            "psnr_db": 37.43502398707727,
            "motion_error": 0.0001532495041222622
          },
          "4": {
            "correct": 6,
            "n": 60,
            "accuracy": 0.1,
            "mse": 0.0003520487623366838,
            "psnr_db": 34.53397178149571,
            "motion_error": 0.00047288371230630824
          },
          "8": {
            "correct": 7,
            "n": 60,
            "accuracy": 0.11666666666666667,
            "mse": 0.0010272062305981915,
            "psnr_db": 29.88342355020737,
            "motion_error": 0.0017400763308008512
          }
        },
        "weights_file": "bcbdd77cbba3404caaa29bd8919979c1",
        "weights_sha256": "c05c3cfa06009871dd54697ab321de35dd0b9812d5c1755d955db337410d5286"
      },
      "without_mse": {
        "initial_val_loss": 0.005029690141439399,
        "best_val_loss": 0.005029690141439399,
        "selected_epoch": 0,
        "initial_components": {
          "mse": {
            "raw": 8.868586992321072e-05,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 0.00028164459182032924,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 0.00010720387217588723,
              "output.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.001,
            "weighted": 0.004735756386353751,
            "gradient_norm": 3.7893179232067244,
            "weighted_gradient_norm": 0.0037893179232067246,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 1.5208265781402588,
              "output.bias": 3.4707372188568115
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
            "gradient_norm": 0.00028164459182032924,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 0.00010720387217588723,
              "output.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.001,
            "weighted": 0.004735756386353751,
            "gradient_norm": 3.7893183599545837,
            "weighted_gradient_norm": 0.003789318359954584,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 1.5208265781402588,
              "output.bias": 3.4707376956939697
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "weights": {
          "mse": 0.0,
          "semantic": 0.001
        },
        "initial_weights_sha256": "7a5b417bfa62043569e4f2270336d2d61663d894fcdb74232cfa0a2f22eff448",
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
            "motion_error": 0.00010930806602118536
          },
          "4": {
            "correct": 3,
            "n": 60,
            "accuracy": 0.05,
            "mse": 0.00023168645469316592,
            "psnr_db": 36.35099356041582,
            "motion_error": 0.0004344219448588168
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
        "weights_file": "d7b780d3d23d4deeb5bd62ddf93dc5dc",
        "weights_sha256": "7a5b417bfa62043569e4f2270336d2d61663d894fcdb74232cfa0a2f22eff448"
      },
      "without_semantic": {
        "initial_val_loss": 0.005029690141439399,
        "best_val_loss": 0.005029690141439399,
        "selected_epoch": 0,
        "initial_components": {
          "mse": {
            "raw": 8.868586992321072e-05,
            "weight": 1.0,
            "weighted": 8.868586992321072e-05,
            "gradient_norm": 0.00028164459182032924,
            "weighted_gradient_norm": 0.00028164459182032924,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 0.00010720387217588723,
              "output.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 3.7893181415806527,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 1.5208265781402588,
              "output.bias": 3.4707374572753906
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
            "gradient_norm": 0.00028164459182032924,
            "weighted_gradient_norm": 0.00028164459182032924,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 0.00010720387217588723,
              "output.bias": 0.0002604438632261008
            },
            "finite": true,
            "probe_n": 40
          },
          "semantic": {
            "raw": 4.735756386353751,
            "weight": 0.0,
            "weighted": 0.0,
            "gradient_norm": 3.7893181415806527,
            "weighted_gradient_norm": 0.0,
            "gradient_norms": {
              "encoder1.0.weight": 0.0,
              "encoder1.0.bias": 0.0,
              "encoder1.2.weight": 0.0,
              "encoder1.2.bias": 0.0,
              "encoder2.0.weight": 0.0,
              "encoder2.0.bias": 0.0,
              "encoder2.2.weight": 0.0,
              "encoder2.2.bias": 0.0,
              "context.0.weight": 0.0,
              "context.0.bias": 0.0,
              "context.2.weight": 0.0,
              "context.2.bias": 0.0,
              "decoder2.0.weight": 0.0,
              "decoder2.0.bias": 0.0,
              "decoder2.2.weight": 0.0,
              "decoder2.2.bias": 0.0,
              "decoder1.0.weight": 0.0,
              "decoder1.0.bias": 0.0,
              "decoder1.2.weight": 0.0,
              "decoder1.2.bias": 0.0,
              "output.weight": 1.5208265781402588,
              "output.bias": 3.4707374572753906
            },
            "finite": true,
            "probe_n": 40
          }
        },
        "weights": {
          "mse": 1.0,
          "semantic": 0.0
        },
        "initial_weights_sha256": "7a5b417bfa62043569e4f2270336d2d61663d894fcdb74232cfa0a2f22eff448",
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
            "motion_error": 0.00010930806602118536
          },
          "4": {
            "correct": 3,
            "n": 60,
            "accuracy": 0.05,
            "mse": 0.00023168645469316592,
            "psnr_db": 36.35099356041582,
            "motion_error": 0.0004344219448588168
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
        "weights_file": "4f4cdaaed0f246438bc27dec874cf771",
        "weights_sha256": "7a5b417bfa62043569e4f2270336d2d61663d894fcdb74232cfa0a2f22eff448"
      }
    },
    "classifier_input_gradient_norm": 141.6748504638672,
    "classifier_second_derivative_finite": true,
    "temporal_context": "framewise; no temporal loss",
    "randomness": "deterministic inference; EOT 1; voting 1",
    "seed": 42
  },
  "weights_file": "5a8688e07c0f4661b87b9f2229f38ce4",
  "weights_sha256": "c05c3cfa06009871dd54697ab321de35dd0b9812d5c1755d955db337410d5286",
  "seconds": 166.81299999999464,
  "split_counts": {
    "train": 120,
    "val": 60
  },
  "full_manifest": "artifacts\\unet-smoke\\purifier-run.json"
}
```

## Технический пример на validation

```json
{
  "created_at": "2026-12-06T17:20:42.085681+00:00",
  "type": "experiment",
  "status": "completed",
  "video_id": "b462889e685a4042b853ff13d7e02f81",
  "classifier_id": "d36715ae4e4245779f43991cb9c821a2",
  "purifier_id": "24f7473907a140f79edbcbb0bfdb2e2d",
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
    "confidence": 0.31013306975364685,
    "correct": false
  },
  "clean_purified": {
    "class": "BasketballDunk",
    "confidence": 0.9994206428527832,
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
    "mse": 0.000979339238256216,
    "psnr_db": 30.090668446803065,
    "motion_error": 0.00155782385263592
  },
  "linf": 0.03137257695198059,
  "iterations": 1,
  "eot": 1,
  "voting": 1,
  "seconds": 9.531999999999243,
  "classifier_weights_sha256": "94f453ee5b9b363b474af703c9deab08531652acc9a2903e3dd3f6e81a5d4a28",
  "purifier_weights_sha256": "c05c3cfa06009871dd54697ab321de35dd0b9812d5c1755d955db337410d5286",
  "attack_success": false,
  "restored": false,
  "previews_file": "8780ad9d156f4358885276ee79be3a31",
  "id": "d4389735f09d466dbf6178fa13a2bdec"
}
```
