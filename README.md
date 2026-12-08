# Video Defense Microservices

Обучение классификатора действий в видео, FGSM-атака и очистка атакованных кадров. FastDVDnet использует пять соседних кадров; восстановление класса после атаки не гарантируется. Используется выборка UCF101: 240 видео, 10 действий, кадры 224×168.

Пять сервисов: Collector, Storage, ML, Web Master и Visualization. Каждый запускается в отдельном Docker-контейнере.

## Запуск

Нужны Python 3.12 и запущенный Docker Desktop.

```bash
pip install -r requirements-api.txt
python scripts/prepare_data.py
docker compose --env-file config/ports.env up --build -d
```

Интерфейс: http://localhost:8760. API: http://localhost:8761/docs.

Учебные аккаунты: `researcher / researcher123` — обучение и эксперименты; `viewer / viewer123` — просмотр и отчёты.

В разделе «Данные» импортировать набор или клип из внешнего источника. В «Моделях» обучить классификатор, затем подготовить FastDVDnet (готовые веса, без повторного обучения). В «Эксперименте» выбрать клип и запустить сравнение. Сохранённые результаты и HTML/JSON-отчёты доступны в «Истории».

Остановка:

```bash
docker compose --env-file config/ports.env down
```

Настройки находятся в `config/`. [Документация](docs/README.md) и [выполнение требований с баллами](docs/requirements.md). Проверки запускаются через GitHub Actions.
