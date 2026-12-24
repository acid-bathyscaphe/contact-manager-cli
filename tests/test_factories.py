import pytest

from contactmanagercli.factories import (
    create_category_filter,
    create_name_search,
    create_email_domain_filter,
    create_pipeline,
)

CONTACTS = [
    {"name": "Alice Smith", "phone": "1", "email": "alice@gmail.com", "category": "work", "added_at": "2026-01-01"},
    {"name": "Bob Jones", "phone": "2", "email": "bob@example.org", "category": "family", "added_at": "2026-01-02"},
    {"name": "Alicia Brown", "phone": "3", "email": "ali@gmail.com", "category": "work", "added_at": "2026-01-03"},
]


def test_category_filter():
    assert len(create_category_filter("WORK")(CONTACTS)) == 2


def test_name_search():
    assert len(create_name_search("ali")(CONTACTS)) == 2


def test_domain_filter():
    assert len(create_email_domain_filter("gmail.com")(CONTACTS)) == 2


def test_domain_filter_at_prefix():
    assert len(create_email_domain_filter("@gmail.com")(CONTACTS)) == 2


def test_pipeline_composes_left_to_right():
    pipeline = create_pipeline([
        create_category_filter("work"),
        create_name_search("alice"),
    ])

    result = pipeline.process(CONTACTS)

    assert [contact["name"] for contact in result] == ["Alice Smith"]


def test_empty_pipeline_returns_new_list():
    pipeline = create_pipeline([])
    result = pipeline.process(CONTACTS)

    assert result == CONTACTS
    assert result is not CONTACTS


def test_invalid_factory_argument():
    with pytest.raises(ValueError):
        create_name_search(" ")