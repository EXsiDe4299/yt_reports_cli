# yt_reports_cli

## Пример запуска

```bash
uv run yt-reports-cli --files stats1.csv stats2.csv --report clickbait
```

![Пример запуска](./images/run_example.png)

## Структура проекта

```text
src
└── yt_reports_cli
    ├── application
    │   ├── interfaces
    │   │   ├── printer.py          # интерфейс сервиса вывода
    │   │   └── reader.py           # интерфейс сервиса чтения
    │   └── use_cases
    │       └── generate_report.py  # основной use-case
    ├── domain
    │   ├── entities
    │   │   └── video_metrics.py    # модель метрик видео
    │   ├── interfaces
    │   │   └── report.py           # интерфейс отчета
    │   └── reports
    │       └── clickbait_report.py # реализация отчета по кликбейтам
    ├── entrypoints
    │   ├── dependencies.py         # сборка зависимостей
    │   └── main.py                 # CLI точка входа
    └── infrastructure
        └── services
            ├── console_printer.py  # вывод в консоль
            └── csv_reader.py       # чтение csv
```

## Архитектура
Проект реализован с использованием DDD.

Слои разделены: Domain => Application => Infrastructure => Entrypoints

## Добавление отчета
Чтобы добавить новый отчет, необходимо:
- реализовать интерфейс `IReport`
- зарегистрировать новый отчет в `src/entrypoints/dependencies.py` в словаре `REPORTS`

## Тесты
Тесты написаны с помощью `pytest`, покрытие 62%.

## Инструменты
Для форматирования кода использовал `black`, для проверки типов `pyright`.

## Дополнительно
Также в [examples/simple_version](./examples/simple_version) есть упрощенная версия проекта. 
Так приложение выглядело до перехода на DDD.
Я добавил ее, чтобы показать, как развивалось мое решение.
Эту версию также можно использовать как альтернативную реализацию, если DDD для такого проекта избыточен.