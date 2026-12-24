# contact-manager-cli

Консольная система управления контактами на Python. Реализованы загрузка и экспорт JSON/CSV, фильтры-замыкания, композиция конвейера, аналитика, декораторы `log_calls`, `count_calls`, `measure_time`, логирование и тесты.

## Структура проекта

```
contact-manager-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── main.py
├── data/
│   ├── contacts.json
│   ├── output.json
│   └── app.log
├── src/
│   └── contactcli/
│       ├── __init__.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── filters.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── contact_book.py
│       ├── pipeline/
│       │   ├── __init__.py
│       │   └── processor.py
│       └── logger.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
└── examples/
    ├── demousage.sh
    └── benchmark.py
```

## Установка

```bash
python -m venv .venv
python -m pip install -e ".[dev]"
```

## Формат данных

Контакт — объект с обязательными строковыми полями `name`, `phone`, `email`, `category`, `added_at`.
Пример: 
```
{
"name":"Alice Smith",
"phone":"+49 111",
"email":"alice@example.com",
"category":"work",
"added_at":"2026-12-01"
}
``` 

## Аргументы CLI

| Аргумент | Назначение |
|---|---|
| `--input` | Обязательный входной JSON/CSV |
| `--output` | Обязательный выходной JSON/CSV |
| `--mode` | Обязательный режим: `process`, `analyze`, `stats` |
| `--verbose` | Подробное логирование DEBUG |
| `--category` | Фильтр по категории |
| `--search` | Поиск подстроки в имени |
| `--domain` | Фильтр/статистика домена почты |
| `--help` | Справка argparse |

## Примеры

```bash
python main.py --input data/input.json --output data/output.json --mode process
python main.py --input data/input.json --output data/output.json --mode process --category work
python main.py --input data/input.json --output data/output.json --mode process --search ali --domain gmail.com
python main.py --input data/input.json --output data/output.json --mode analyze --verbose
python main.py --input data/input.json --output data/output.csv --mode stats
```

Коды возврата: `0` — успех; `1` — ошибка файловой системы; `2` — ошибка доступа; `3` — некорректные данные.

## Тестирование

```bash
python -m pytest -q
python -m pytest --cov=contactmanagercli --cov-report=term-missing
```

## Профилирование

### cProfile

Команда запускает режим `process` и выводит функции, отсортированные по накопленному времени:

```bash
python -m cProfile -s cumulative main.py -i data/input.json
```

### timeit

`benchmark.py` запускает `ContactBook.group_by_category()` и `ContactBook.count_email_domains()`. Обе функции вызываются на одном загруженном наборе контактов 1000 раз. Скрипт выводит общее время и среднее время одного вызова.
После чего пять раз запускается CLI в режимах `process`, `analyze` и `stats`, измеряется полное время каждого запуска и выводится среднее значение.

```bash
python examples/benchmark.py
```

## Автор

Шистеров Андрей ИТ-1

## GitHub

Ссылка на публичный репозиторий: https://github.com/acid-bathyscaphe/contact-manager-cli
