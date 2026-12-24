import json, pytest
from contactmanagercli.analyzers import ContactBook
from contactmanagercli.pipeline import Pipeline
CONTACTS = [
 {"name":"Alice","phone":"1","email":"alice@gmail.com","category":"work","added_at":"2026-01-01"},
 {"name":"Bob","phone":"2","email":"bob@example.org","category":"family","added_at":"2026-01-02"},
 {"name":"Alicia","phone":"3","email":"alice@gmail.com","category":"work","added_at":"2026-01-03"},
]
def test_magic_methods():
    book=ContactBook(CONTACTS); assert len(book)==3; assert str(book)=="ContactBook(contacts=3)"; assert len(list(book))==3
def test_call_filter_returns_new_book():
    book = ContactBook(CONTACTS)
    pipeline = Pipeline([
        lambda contacts: contacts[:1]
    ])
    result = book(pipeline)
    assert isinstance(result, ContactBook)
    assert len(result) == 1
    assert result is not book
def test_contacts_are_defensive_copy():
    book=ContactBook(CONTACTS); rows=book.contacts; rows[0]["name"]="Changed"; assert book.contacts[0]["name"]=="Alice"
def test_duplicate_detection(): assert len(ContactBook(CONTACTS).find_duplicates())==2
def test_group_by_category(): assert len(ContactBook(CONTACTS).group_by_category()["work"])==2
def test_count_email_domains(): assert ContactBook(CONTACTS).count_email_domains()=={"gmail.com":2,"example.org":1}
def test_from_json(tmp_path):
    path=tmp_path/"contacts.json"; path.write_text(json.dumps(CONTACTS),encoding="utf-8"); assert len(ContactBook.from_json(path))==3
def test_from_csv_and_export(tmp_path):
    source=tmp_path/"contacts.csv"; output=tmp_path/"copy.csv"; book=ContactBook(CONTACTS); book.export(source); assert len(ContactBook.from_csv(source))==3; ContactBook.from_csv(source).export(output)
def test_invalid_contact():
    with pytest.raises(ValueError): ContactBook([{"name":"Alice"}])
def test_invalid_json_root(tmp_path):
    path=tmp_path/"bad.json"; path.write_text('{"name":"Alice"}',encoding="utf-8")
    with pytest.raises(ValueError): ContactBook.from_json(path)
