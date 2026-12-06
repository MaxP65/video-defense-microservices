# Эксперименты

Текущая защита: [FastDVDnet](defences/fastdvdnet.md), [протокол](runs/fastdvdnet-protocol.md), [проверка σ5](runs/fastdvdnet-sigma5.md), [кандидат σ15](runs/fastdvdnet-sigma15.md).

Предыдущее расширение: [предварительный протокол 10 классов](runs/expanded-protocol.md), [механизм очистителя](defences/purifier.md), [результаты](runs/expanded.md).

Карточки генерируются из сохранённых JSON: `python scripts/experiments/document_experiments.py --source artifacts/expanded --output docs/experiments/runs/expanded.md --title "10 классов: 224×168"`. Для проверки добавить `--check`. Smoke и неудачные попытки сохраняются отдельно. Исторические local/docker/final относятся к прежнему протоколу 3 классов 48×48, auth — к проверке прав; эти результаты не объединяются.

Попытки улучшения до FastDVDnet: [semantic](runs/semantic-protocol.md), [focused](runs/focused-protocol.md), [U-Net](runs/unet-protocol.md). Их контрольные запуски не прошли критерии или были прерваны после выбора FastDVDnet; они не развёрнуты. Карточки smoke и полных запусков сохранены отдельно. В первом semantic `previous` обозначает однопроходный smoke, а не исходный MSE-checkpoint: его результат 16/60 FGSM2 получен отдельно; эти сравнения нельзя подменять.
