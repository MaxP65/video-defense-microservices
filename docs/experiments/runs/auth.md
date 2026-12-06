# Проверка авторизации

Сгенерировано из `artifacts/auth/*-run.json` и `artifacts/auth/demo.json`.
Веса и исходные видео не входят в Git. Test не использован для выбора весов.

## api-run

```json
{
  "type": "auth_api_check",
  "status": "completed",
  "date": "2026-12-06",
  "anonymous": 401,
  "wrong_password": 401,
  "viewer_read": "passed",
  "viewer_report_export": "passed",
  "viewer_write": 403,
  "direct_gateway_viewer_write": 403,
  "researcher_import": "passed; duplicate data unchanged",
  "logout": "passed; old session revoked",
  "models_preserved": 4,
  "runs_preserved": 6,
  "new_ml_experiments": 0,
  "split_counts": {},
  "full_manifest": "artifacts\\auth\\api-run.json"
}
```

## ui-run

```json
{
  "type": "auth_ui_check",
  "status": "completed",
  "date": "2026-12-06",
  "checks": [
    "login form",
    "invalid password message",
    "viewer has no training or run forms",
    "viewer opens stored experiment and report link",
    "logout returns to login",
    "researcher sees training controls"
  ],
  "ml_models_changed": false,
  "ml_experiments_started": 0,
  "split_counts": {},
  "full_manifest": "artifacts\\auth\\ui-run.json"
}
```
