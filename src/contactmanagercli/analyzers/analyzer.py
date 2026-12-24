from __future__ import annotations

import csv
import json
import logging
from collections import Counter, defaultdict
from pathlib import Path

from ..decorators.tools import log_calls, count_calls, measure_time

REQUIRED_FIELDS = ("name", "phone", "email", "category", "added_at")
logger = logging.getLogger("contactmanagercli")

class ContactBook:
    """Инкапсулированная коллекция контактов с JSON/CSV вводом-выводом."""
    def __init__(self, contacts=()):
        self._contacts = [self._validate_contact(c, i) for i, c in enumerate(contacts, 1)]
        self._history = []

    @staticmethod
    def _validate_contact(contact, index=1):
        if not isinstance(contact, dict):
            raise ValueError(f"Контакт №{index} должен быть словарём")
        missing = set(REQUIRED_FIELDS) - contact.keys()
        if missing:
            raise ValueError(f"В контакте №{index} отсутствуют поля: {', '.join(sorted(missing))}")
        result = {key: contact[key] for key in REQUIRED_FIELDS}
        if not all(isinstance(value, str) for value in result.values()):
            raise ValueError(f"Все поля контакта №{index} должны быть строками")
        if not result["name"].strip():
            raise ValueError(f"Имя контакта №{index} не может быть пустым")
        if "@" not in result["email"] or result["email"].startswith("@"):
            raise ValueError(f"Некорректный email контакта №{index}")
        return result

    @classmethod
    @log_calls
    def from_json(cls, path):
        path = Path(path)
        with path.open(encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("Корнем JSON должен быть массив контактов")
        logger.info("Загружено контактов из JSON: %d", len(data))
        return cls(data)

    @classmethod
    @log_calls
    def from_csv(cls, path):
        with Path(path).open(encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames is None or not set(REQUIRED_FIELDS).issubset(reader.fieldnames):
                raise ValueError("CSV не содержит все обязательные столбцы")
            contacts = list(reader)
        logger.info("Загружено контактов из CSV: %d", len(contacts))
        return cls(contacts)

    def export(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix.casefold() == ".json":
            with path.open("w", encoding="utf-8") as file:
                json.dump(self._contacts, file, ensure_ascii=False, indent=2)
        elif path.suffix.casefold() == ".csv":
            with path.open("w", encoding="utf-8", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=REQUIRED_FIELDS)
                writer.writeheader(); writer.writerows(self._contacts)
        else:
            raise ValueError("Формат экспорта должен быть .json или .csv")
        logger.info("Экспортировано контактов: %d", len(self))

    @measure_time
    @log_calls
    @count_calls
    def find_duplicates(self):
        counts = Counter(c["email"].casefold() for c in self._contacts)
        return [dict(c) for c in self._contacts if counts[c["email"].casefold()] > 1]

    @measure_time
    @log_calls
    @count_calls
    def group_by_category(self):
        groups = defaultdict(list)
        for contact in self._contacts: groups[contact["category"]].append(dict(contact))
        return dict(groups)

    @measure_time
    @log_calls
    @count_calls
    def count_email_domains(self):
        return dict(Counter(c["email"].rsplit("@", 1)[-1].casefold() for c in self._contacts))

    def __len__(self): return len(self._contacts)
    def __iter__(self): return iter(self.contacts)
    def __str__(self): return f"ContactBook(contacts={len(self)})"
    def __call__(self, pipeline):
        return type(self)(
            pipeline.process([dict(c) for c in self._contacts])
        )
    @property
    def contacts(self): return [dict(c) for c in self._contacts]
    def history(self): return self._history.copy()
