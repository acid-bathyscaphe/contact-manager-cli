import json

from contactmanagercli.analyzers import ContactBook
from contactmanagercli.factories import (
    create_category_filter,
    create_name_search,
    create_pipeline,
)
from contactmanagercli.pipeline import Pipeline


CONTACTS = [
    {
        "name": "Zoe",
        "phone": "3",
        "email": "zoe@example.org",
        "category": "work",
        "added_at": "2026-01-03",
    },
    {
        "name": "Anna",
        "phone": "1",
        "email": "anna@gmail.com",
        "category": "family",
        "added_at": "2026-01-01",
    },
    {
        "name": "Mike",
        "phone": "2",
        "email": "mike@gmail.com",
        "category": "work",
        "added_at": "2026-01-02",
    },
]


def test_create_pipeline_returns_pipeline():
    """Проверяет создание экземпляра Pipeline через фабрику."""
    pipeline = create_pipeline([
        create_category_filter("work")
    ])
    print(type(pipeline))
    print(type(pipeline).__module__)
    print(isinstance(pipeline, Pipeline))

    assert isinstance(pipeline, Pipeline)
    assert len(pipeline) == 1


def test_pipeline_add_filter():
    """Проверяет добавление фильтра в конвейер."""
    pipeline = Pipeline()

    pipeline.add_filter(create_category_filter("work"))

    assert len(pipeline) == 1


def test_pipeline_process():
    """Проверяет последовательное выполнение фильтров."""
    pipeline = create_pipeline([
        create_category_filter("work"),
        create_name_search("mike"),
    ])

    result = pipeline.process(CONTACTS)

    assert len(result) == 1
    assert result[0]["name"] == "Mike"


def test_pipeline_order():
    """Проверяет порядок выполнения фильтров."""
    pipeline = create_pipeline([
        create_name_search("a"),
        create_category_filter("family"),
    ])

    result = pipeline.process(CONTACTS)

    assert [contact["name"] for contact in result] == ["Anna"]


def test_pipeline_len():
    """Проверяет количество фильтров в конвейере."""
    pipeline = create_pipeline([
        create_category_filter("work"),
        create_name_search("a"),
    ])

    assert len(pipeline) == 2


def test_pipeline_iter():
    """Проверяет возможность перебора фильтров."""
    first_filter = create_category_filter("work")
    second_filter = create_name_search("a")

    pipeline = create_pipeline([first_filter, second_filter])

    assert list(pipeline) == [first_filter, second_filter]


def test_empty_pipeline():
    """Проверяет работу конвейера без фильтров."""
    pipeline = Pipeline()

    result = pipeline.process(CONTACTS)

    assert result == CONTACTS
    assert result is not CONTACTS


def test_pipeline_does_not_change_original_contacts():
    """Проверяет, что исходный список не изменяется."""
    pipeline = create_pipeline([
        create_category_filter("work")
    ])

    original = [dict(contact) for contact in CONTACTS]

    pipeline.process(CONTACTS)

    assert CONTACTS == original


def test_process_contacts(tmp_path):
    """Проверяет полный цикл загрузки, обработки и экспорта."""
    input_path = tmp_path / "input.json"
    output_path = tmp_path / "output.json"

    input_path.write_text(
        json.dumps(CONTACTS),
        encoding="utf-8",
    )

    book = ContactBook.from_json(input_path)

    pipeline = Pipeline()
    result = pipeline.process(book.contacts)

    result.sort(key=lambda contact: contact["name"])

    processed_book = ContactBook(result)
    processed_book.export(output_path)

    assert len(processed_book) == 3
    assert [contact["name"] for contact in result] == [
        "Anna",
        "Mike",
        "Zoe",
    ]

    exported = ContactBook.from_json(output_path)

    assert len(exported) == 3


def test_process_contacts_with_filters(tmp_path):
    """Проверяет полный цикл обработки с фильтрацией."""
    input_path = tmp_path / "input.json"
    output_path = tmp_path / "output.json"

    input_path.write_text(
        json.dumps(CONTACTS),
        encoding="utf-8",
    )

    book = ContactBook.from_json(input_path)

    pipeline = Pipeline([
        create_category_filter("work")
    ])

    result = pipeline.process(book.contacts)

    result.sort(key=lambda contact: contact["name"])

    processed_book = ContactBook(result)
    processed_book.export(output_path)

    assert [contact["name"] for contact in result] == [
        "Mike",
        "Zoe",
    ]

    exported = ContactBook.from_json(output_path)

    assert len(exported) == 2
