### Итоговый проект: contact-manager-cli

> Разработка профессиональной консольной утилиты
> Курс «Программирование на Python»

---

## 1. Титульная часть

| Поле | Значение                   |
|---|----------------------------|
| Название проекта | `contact-manager-cli`      |
| Предметная область| Система управления контактами |
| Автор | Шистеров Андрей            |
| Группа | ИТ-1                       |
| Репозиторий | https://github.com/acid-bathyscaphe/contact-manager-cli                           |
| Дата сдачи | 23.11                      |
| Версия | 1.0.0                      |

---

## 2. Описание предметной области

### 2.1. Что делает проект

Консольное приложение для хранения, поиска и фильтрации контактов.
Пользователь хранит контакты в JSON-файле и может искать их по категориям,
имени и домену электронной почты.

### 2.2. Какие данные обрабатываются

| Поле     | Тип   | Описание                 |
|----------|-------|--------------------------|
| name	    | str	  | Имя и фамилия контакта   |
| phone	   | str	  | Номер телефона           |
| email	   | str	  | Адрес электронной почты  |
| category | 	str	 | Категория контакта       |
| added_at | 	str	 | Дата добавления контакта |

Формат входного файла: `.json`, `.csv`

Обоснование выбора формата: JSON позволяет удобно хранить записи с несколькими полями в структурированном виде.
Дополнительно реализована поддержка CSV, которая позволяет работать с контактами в табличном формате

### 2.3. Пример входных данных

```
[
    {
        "name": "Иван Петров",
        "phone": "+7-921-123-45-67",
        "email": "ivan@example.com",
        "category": "работа",
        "added_at": "2026-01-15"
    },
    {
        "name": "Мария Сидорова",
        "phone": "+7-911-987-65-43",
        "email": "maria@gmail.com",
        "category": "учёба",
        "added_at": "2026-02-20"
    },
    {
        "name": "Алексей Козлов",
        "phone": "+7-903-555-12-34",
        "email": "alex@example.com",
        "category": "работа",
        "added_at": "2026-03-05"
    }
]
```

---

## 3. Архитектура проекта

### 3.1. Структура каталогов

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
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
└── examples/
    ├── demousage.sh
    └── benchmark.py
```

### 3.2. Описание модулей

| Модуль | Назначение | Связь с ЛР |
|---|---|:---:|
| `factories/` | Фабрики-замыкания для фильтрации данных | ЛР 8 |
| `decorators/` | Декораторы логирования и подсчёта вызовов | ЛР 8 |
| `analyzers/` | Класс-анализатор с магическими методами | ЛР 7, 9 |
| `pipeline/` | Класс-конвейер последовательной обработки | ЛР 8 |
| `logger.py` | Настройка логирования | ЛР 11 |
| `main.py` | CLI-интерфейс | ЛР 10 |
| `tests/` | Юнит-тесты | ЛР 12 |

### 3.3. Реализованные компоненты

Фабрики-замыкания:
- `create_category_filter(category)` — создаёт фильтр, оставляющий контакты указанной категории
- `create_name_search(query)` — создаёт фильтр для поиска контактов по части имени
- `create_email_domain_filter(domain)` — создаёт фильтр по домену электронной почты
- `create_pipeline(filters)` — создаёт конвейер обработки контактов на основе переданного списка фильтров

Декораторы:
- `@log_calls` — логирование вызовов
- `@count_calls` — подсчёт вызовов
- `@measure_time` — измерение продолжительности выполнения функции и запись результата в логи

**Класс-методы:**
- `ContactBook.from_json(path)` — создаёт экземпляр класса ContactBook, загружая контакты из JSON-файла
- `ContactBook.from_csv(path)` — создаёт экземпляр класса ContactBook, загружая контакты из CSV-файла

Магические методы:
- `__len__`, `__str__`, `__call__`, `__iter__`

### 3.4. Аргументы CLI

| Аргумент | Короткий | Тип | Назначение                                       |
|---|:--------:|---|--------------------------------------------------|
| `--input` |   `-i`   | `str` | путь к входному файлу                            |
| `--output` |   `-o`   | `str` | путь к выходному файлу                           |
| `--mode` |   `-m`   | `str` | режим работы (`process`/`analyze`/`stats`)       |
| `--verbose` |   `-v`   | флаг | подробный вывод                                  |
| `--category` |   `-c`   | `str` | фильтрация контактов по категории                |
| `--search` |   `-s`   | `str` | поиск контактов по имени                         |
| `--domain` |   `-d`   | `str` | фильтрация контактов по домену электронной почты |

---

## 4. Результаты тестирования

### 4.1. Сводка тестов

| Показатель | Значение |
|---|:--------:|
| Всего тестов |    29    |
| Пройдено |    29    |
| Провалено |    0     |
| Покрытие кода |   94%    |

### 4.2. Вывод запуска тестов

```
======================================================================================================= test session starts =======================================================================================================
platform win32 -- Python 3.13.0, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\User\AppData\Local\Programs\Python\Python313\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\User\Downloads\contact-manager-cli-updated (1)\contact-manager-cli
configfile: pyproject.toml
plugins: cov-7.1.0
collected 29 items                                                                                                                                                                                                                 

tests/test_analyzers.py::test_magic_methods PASSED                                                                                                                                                                           [  3%] 
tests/test_analyzers.py::test_call_filter_returns_new_book PASSED                                                                                                                                                            [  6%] 
tests/test_analyzers.py::test_contacts_are_defensive_copy PASSED                                                                                                                                                             [ 10%] 
tests/test_analyzers.py::test_duplicate_detection PASSED                                                                                                                                                                     [ 13%] 
tests/test_analyzers.py::test_group_by_category PASSED                                                                                                                                                                       [ 17%] 
tests/test_analyzers.py::test_count_email_domains PASSED                                                                                                                                                                     [ 20%] 
tests/test_analyzers.py::test_from_json PASSED                                                                                                                                                                               [ 24%]
tests/test_analyzers.py::test_from_csv_and_export PASSED                                                                                                                                                                     [ 27%]
tests/test_analyzers.py::test_invalid_contact PASSED                                                                                                                                                                         [ 31%] 
tests/test_analyzers.py::test_invalid_json_root PASSED                                                                                                                                                                       [ 34%]
tests/test_decorators.py::test_measure_time_returns_original_result PASSED                                                                                                                                                   [ 37%] 
tests/test_decorators.py::test_measure_time_logs_even_when_function_raises PASSED                                                                                                                                            [ 41%] 
tests/test_factories.py::test_category_filter PASSED                                                                                                                                                                         [ 44%] 
tests/test_factories.py::test_name_search PASSED                                                                                                                                                                             [ 48%]
tests/test_factories.py::test_domain_filter PASSED                                                                                                                                                                           [ 51%] 
tests/test_factories.py::test_domain_filter_at_prefix PASSED                                                                                                                                                                 [ 55%] 
tests/test_factories.py::test_pipeline_composes_left_to_right PASSED                                                                                                                                                         [ 58%] 
tests/test_factories.py::test_empty_pipeline_returns_new_list PASSED                                                                                                                                                         [ 62%] 
tests/test_factories.py::test_invalid_factory_argument PASSED                                                                                                                                                                [ 65%] 
tests/test_pipeline.py::test_pipeline_add_filter PASSED                                                                                                                                                                      [ 72%] 
tests/test_pipeline.py::test_pipeline_process PASSED                                                                                                                                                                         [ 75%] 
tests/test_pipeline.py::test_pipeline_order PASSED                                                                                                                                                                           [ 79%] 
tests/test_pipeline.py::test_pipeline_len PASSED                                                                                                                                                                             [ 82%] 
tests/test_pipeline.py::test_pipeline_iter PASSED                                                                                                                                                                            [ 86%] 
tests/test_pipeline.py::test_empty_pipeline PASSED                                                                                                                                                                           [ 89%] 
tests/test_pipeline.py::test_pipeline_does_not_change_original_contacts PASSED                                                                                                                                               [ 93%] 
tests/test_pipeline.py::test_process_contacts PASSED                                                                                                                                                                         [ 96%] 
tests/test_pipeline.py::test_process_contacts_with_filters PASSED                                                                                                                                                            [100%] 

======================================================================================================= 29 passed in 0.30s ========================================================================================================
```

### 4.3. Отчёт о покрытии кода

```
Name                                              Stmts   Miss  Cover
---------------------------------------------------------------------
src\contactmanagercli\__init__.py                     4      0   100%
src\contactmanagercli\analyzers\__init__.py           2      0   100%
src\contactmanagercli\analyzers\analyzer.py          86      6    93%
src\contactmanagercli\decorators\__init__.py          2      0   100%
src\contactmanagercli\decorators\tools.py            28      0   100%
src\contactmanagercli\factories\__init__.py           2      0   100%
src\contactmanagercli\factories\transformers.py      25      0   100%
src\contactmanagercli\pipeline\__init__.py            2      0   100%
src\contactmanagercli\pipeline\processor.py          14      0   100%
tests\__init__.py                                     0      0   100%
tests\test_analyzers.py                              27      0   100%
tests\test_decorators.py                             21      1    95%
tests\test_factories.py                              23      0   100%
tests\test_pipeline.py                               70      0   100%
---------------------------------------------------------------------
TOTAL                                               306      7    98%


```

### 4.4. Что покрывают тесты

| Модуль | Количество тестов | Что проверяется |
|---|:-----------------:|---|
| Фабрики |         7         | фильтрация по категории, имени и домену, композиция фильтров, пустой ввод, некорректные аргументы |
| Декораторы |         2         | 	сохранение результата функции и запись времени при обычном выполнении и исключении |
| Класс-анализатор |        10         | магические методы, копирование контактов, поиск дубликатов, группировка, подсчёт доменов, загрузка JSON/CSV и проверка некорректных данных |
| Конвейер |        10         | 	создание конвейера, добавление и последовательное применение фильтров, длина, итерация и сохранение исходных контактов |
| Граничные случаи |         6         | Работа конвейера без фильтров, обработка некорректных аргументов фабрик, контактов с отсутствующими обязательными полями, JSON с неверной структурой и исключений при выполнении декорируемой функции. |

---

## 5. Результаты профилирования

### 5.1. Профилирование через `cProfile`

Команда запуска:
```
python -m cProfile -s cumulative main.py -i data/[input] --mode process
```

Топ-5 функций по времени выполнения:

| Функция                   | Вызовов | Общее время (сек) |
|---------------------------|:-------:|:-----------------:|
| __init__.py:1(<module>)	  |   8	    |      0.103        |
| builtins.exec	            |  34/1	  |       0.078       |
| main.py:1(<module>)	      |   1	    |       0.078       |
| _find_and_load	           |  47/5	  |       0.072       |
| _find_and_load_unlocked	  |  47/5	  |       0.072       | 

### 5.2. Профилирование через `timeit`

| Функция | 1000 вызовов (сек) | Один вызов (мс) |
|---|:---:|:---:|
| group_by_category | 0.002233 |  0.00000223 |
| count_email_domains | 0.003889 | 0.00000389 |

### 5.3. Сравнение режимов работы

| Режим | Время выполнения (сек) |
|---|:---:|
| `process` | 0.181467 |
| `analyze` | 0.151731 |
| `stats` | 0.148445 |

### 5.4. Узкое место и рекомендация по оптимизации

Найденное узкое место: наибольшая часть времени выполнения приходится на импорт и загрузку модулей Python.
В частности, заметное накопленное время имеют операции _find_and_load и _find_and_load_unlocked.
Это связано с подготовкой программы к запуску и загрузкой необходимых зависимостей.

Рекомендация:
Можно рассмотреть сокращение количества импортируемых модулей и исключение ненужных зависимостей.
Также можно использовать отложенный импорт модулей, которые требуются только в отдельных режимах работы программы.

---

## 6. Выводы

### 6.1. Что удалось

- Разработана система управления контактами с поддержкой форматов JSON и CSV.
- Реализованы фабрики-замыкания для фильтрации и поиска контактов, а также конвейер последовательной обработки данных.
- Создан класс ContactBook с альтернативными конструкторами, магическими методами и аналитическими функциями.
- Реализован CLI с тремя режимами работы, обработкой ошибок и системой логирования.

### 6.2. Что не удалось / возникшие трудности

- Возникли трудности с организацией импортов между модулями пакета при использовании структуры src.
- При рефакторинге конвейера потребовалось согласовать работу фабрики create_pipeline, класса Pipeline и класса ContactBook.

### 6.3. Что можно улучшить в будущем
 
- Добавить автоматический запуск тестов при внесении изменений в репозиторий с помощью GitHub Actions.
- Оптимизировать наиболее затратные операции обработки контактов по результатам профилирования. 

---

## Приложение А. Примеры запуска

```
python main.py -i data/contacts.json --mode process --category работа
python main.py -i data/contacts.json --mode analyze --search "Иван"
python main.py -i data/contacts.json --mode stats
python main.py -i data/contacts.json --mode process -v
```

## Приложение Б. Пример содержимого `data/app.log`

```
2026-12-22 13:17:26,371 | DEBUG | contactmanager | Вызов ContactBook.from_json
2026-12-22 13:17:26,372 | INFO | contactmanager | Загружено контактов из JSON: 3
2026-12-22 13:17:26,372 | DEBUG | contactmanager | Завершён вызов ContactBook.from_json
2026-12-22 13:17:26,372 | INFO | contactmanager | Экспортировано контактов: 1
2026-12-22 13:17:26,372 | INFO | contactmanager | Обработано контактов: 1
2026-12-22 13:17:27,515 | DEBUG | contactmanager | Вызов ContactBook.from_json
```

## Приложение В. История коммитов

```
* 0412bce (HEAD -> main) test: add sample input data
* cad467d fix: add missing package initialization files
* 2a2d431 docs: add project license
*   08ce012 (origin/main) merge: integrate cli tooling feature
|\
| * f66dd2a (origin/feature/cli-tooling, feature/cli-tooling) docs: document installation and project usage
| * 52dbfb6 build: add package and development configuration
| * 86bb209 test: add decorator tests
| * 3dd56bd feat(decorators): add logging and timing utilities
| * 333c0ef feat(cli): add process, analyze and stats modes
|/
*   8905403 merge: integrate contact book feature

```

*Отчёт подготовлен в рамках итогового проекта курса «Программирование на Python».*