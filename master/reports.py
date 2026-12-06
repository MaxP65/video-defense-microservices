import json
import math
import re
from html import escape


def number(value, digits=3):
    return (
        f"{value:.{digits}f}"
        if isinstance(value, (int, float)) and math.isfinite(value)
        else "—"
    )


def accuracy(value):
    if not value or not value.get("n"):
        return "—"
    return (
        f"{value['correct']}/{value['n']} ({100 * value['correct'] / value['n']:.1f}%)"
    )


def loss_chart(history):
    if not history:
        return ""
    values = [float(v[key]) for v in history for key in ("train_loss", "val_loss")]
    if not all(math.isfinite(v) for v in values):
        return "<p>График недоступен: некорректные значения loss.</p>"
    top = max(max(values), 1e-12)
    paths = []
    for key, color in (("train_loss", "#0f609b"), ("val_loss", "#00a4bd")):
        points = " ".join(
            f"{30 + i * 570 / max(len(history) - 1, 1):.2f},{160 - 130 * row[key] / top:.2f}"
            for i, row in enumerate(history)
        )
        paths.append(
            f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="2.5"/>'
        )
    return f'<h2>Обучение</h2><p>Синий: train · голубой: validation. Ось X — эпохи, Y — loss.</p><svg viewBox="0 0 640 185" role="img" aria-label="График loss"><path d="M30 20V160H610" fill="none" stroke="#cbd5e1"/>{"".join(paths)}<text x="30" y="180">1</text><text x="570" y="180">{len(history)}</text><text x="30" y="16">{number(top)}</text></svg>'


def render_report(run):
    title = (
        "Подготовка FastDVDnet"
        if run.get("type") == "preparation"
        else "Обучение модели"
        if run.get("type") in {"training", "preparation"}
        else "Атака и очистка видео"
    )
    rows = []
    if run.get("type") in {"training", "preparation"}:
        diagnosis = run.get("diagnostics", {})
        rows = [
            (
                "Подготовка",
                "Готовый FastDVDnet; без оптимизатора"
                if run.get("type") == "preparation"
                else "Обучение",
            ),
            ("Решение диагностики", diagnosis.get("decision", "ещё не принято")),
            (
                "Эпохи",
                f"{run.get('epoch', 0)} / {run.get('parameters', {}).get('epochs', '—')}",
            ),
            (
                "Validation loss до / после",
                f"{number(diagnosis.get('initial_val_loss'), 6)} / {number(diagnosis.get('best_val_loss'), 6)}",
            ),
        ]
        if run.get("type") == "preparation":
            rows = [
                row
                for row in rows
                if row[0] not in {"Эпохи", "Validation loss до / после"}
            ]
        if "gaussian_purified" in diagnosis:
            rows.extend(
                [
                    ("Уровень подавления", f"{run.get('noise_sigma')} / 255"),
                    (
                        "PSNR Gaussian до / после",
                        f"{number(diagnosis['gaussian_baseline']['psnr_db'], 2)} / {number(diagnosis['gaussian_purified']['psnr_db'], 2)} дБ",
                    ),
                    ("Временной контекст", diagnosis.get("temporal_context")),
                ]
            )
        if "clean" in diagnosis:
            for key, label in (
                ("clean", "Исходные клипы"),
                ("attacked_baseline", "После FGSM"),
                ("purified", "После очистки"),
                ("clean_purified", "Чистые клипы с очисткой"),
            ):
                rows.append((label, accuracy(diagnosis.get(key))))
        elif "validation" in diagnosis:
            rows.append(("Точность на validation", accuracy(diagnosis["validation"])))
    else:
        rows = [
            ("Видео", run.get("video_name", run.get("video_id", "—"))),
            ("Правильный класс", run.get("true_class", "—")),
            ("Split", run.get("split", "—")),
            ("Протокол", run.get("protocol", "—")),
            ("Выборка", f"n={run.get('n', '—')}"),
            ("ε", number(run.get("epsilon"), 6)),
            ("Фактический L∞", number(run.get("linf"), 6)),
            ("Атака успешна", "да" if run.get("attack_success") else "нет"),
            (
                "Класс восстановлен",
                "не применимо"
                if run.get("adaptive")
                else "да"
                if run.get("restored")
                else "нет",
            ),
            (
                "PSNR до / после, дБ",
                f"{number(run.get('attacked_quality', {}).get('psnr_db'), 2)} / {number(run.get('purified_quality', {}).get('psnr_db'), 2)}",
            ),
        ]
        for key, label in (
            ("clean", "Исходное"),
            ("attacked", "Атакованное"),
            ("purified", "Очищенное"),
        ):
            item = run.get(key, {})
            rows.append(
                (
                    label,
                    f"{item.get('class', '—')} · {number(100 * item.get('confidence', 0), 1)}% · {'верно' if item.get('correct') else 'ошибка'}",
                )
            )
    rows.extend(
        [
            ("Статус", run.get("status", "—")),
            ("Время, с", number(run.get("seconds"), 2)),
            ("Дата UTC", run.get("created_at", "не записана в старой версии")),
            ("ID", run.get("id", "—")),
        ]
    )
    table = "".join(
        f"<tr><th>{escape(str(key))}</th><td>{escape(str(value))}</td></tr>"
        for key, value in rows
    )
    previews = []
    for key, label in (
        ("clean", "Исходное"),
        ("attacked", "Атака"),
        ("purified", "Очистка"),
    ):
        frames = run.get("previews", {}).get(key, [])
        if frames and re.fullmatch(r"data:image/png;base64,[A-Za-z0-9+/=]+", frames[0]):
            previews.append(
                f'<figure><img src="{frames[0]}" alt="{label}"><figcaption>{label}</figcaption></figure>'
            )
    metadata = {k: v for k, v in run.items() if k != "previews"}
    raw = escape(json.dumps(metadata, ensure_ascii=False, indent=2))
    return f"""<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>VCR-Bench Lab · {title}</title><style>
body{{font:15px/1.6 system-ui,sans-serif;color:#1c3038;max-width:900px;margin:48px auto;padding:0 24px}}h1{{font-size:30px;line-height:1.2}}h2{{font-size:20px;margin-top:30px}}.brand{{color:#0f609b;font-weight:700;letter-spacing:2px}}table{{border-collapse:collapse;width:100%}}th,td{{padding:10px 12px;border-bottom:1px solid #e2e8e8;text-align:left;overflow-wrap:anywhere}}th{{width:40%;font-weight:500;color:#647478}}.note{{padding:16px;background:#f2f6f5;border-left:3px solid #0f609b}}.frames{{display:flex;gap:16px}}figure{{margin:20px 0;flex:1}}img{{width:100%;border-radius:8px}}figcaption{{color:#647478}}pre{{font-size:11px;white-space:pre-wrap;overflow-wrap:anywhere;background:#f7f9f8;padding:16px}}svg{{width:100%;max-height:240px}}@media print{{body{{margin:15px;font-size:11px}}pre{{font-size:8px}}.note,tr{{break-inside:avoid}}}}@media(max-width:600px){{body{{margin:24px auto}}.frames{{gap:8px}}}}
</style><p class="brand">VCR-Bench / Lab</p><h1>{title}</h1><p>Отчёт о сохранённом запуске. Расчёты при открытии отчёта не повторяются.</p><table>{table}</table>
<div class="frames">{"".join(previews)}</div>{loss_chart(run.get("history", []))}
<p class="note">Диагностика модели и одиночный FGSM-пример не подтверждают общую устойчивость. Classifier-only и adaptive — разные протоколы. Успех обычной атаки считается только для исходно верного предсказания; adaptive — по всей цепочке с очистителем. Шаги, EOT, voting, split и знаменатели записаны ниже. Если запуск не завершён, результаты частичные.</p>
<h2>Параметры и воспроизводимость</h2><p>Конфигурация, история, seed, split, нормы градиентов и хеши приведены в сохранённых данных запуска. Для старых записей некоторые поля могут отсутствовать.</p><pre>{raw}</pre></html>"""
