# Эксперименты

Текущая версия: [предварительный протокол 10 классов](runs/expanded-protocol.md), [механизм очистителя](defences/purifier.md), [результаты](runs/expanded.md).

Карточки генерируются из сохранённых JSON: `python scripts/experiments/document_experiments.py --source artifacts/expanded --output docs/experiments/runs/expanded.md --title "10 классов: 224×168"`. Для проверки добавить `--check`. Smoke и неудачные попытки сохраняются отдельно. Исторические local/docker/final относятся к прежнему протоколу 3 классов 48×48, auth — к проверке прав; эти результаты не объединяются.
