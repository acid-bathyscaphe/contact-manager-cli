from collections.abc import Callable
Contact = dict[str, str]
Filter = Callable[[list[Contact]], list[Contact]]

def _required_text(value, label):
    if not isinstance(value, str) or not value.strip(): raise ValueError(f"{label} не должен быть пустым")
    return value.strip()

def create_category_filter(category: str) -> Filter:
    expected = _required_text(category, "Категория").casefold()
    def category_filter(contacts): return [c for c in contacts if c["category"].casefold() == expected]
    category_filter.__name__ = "category_filter"
    return category_filter

def create_name_search(query: str) -> Filter:
    expected = _required_text(query, "Поисковый запрос").casefold()
    def name_search(contacts): return [c for c in contacts if expected in c["name"].casefold()]
    name_search.__name__ = "name_search"
    return name_search

def create_email_domain_filter(domain: str) -> Filter:
    expected = _required_text(domain, "Домен").lstrip("@").casefold()
    def email_domain_filter(contacts):
        return [c for c in contacts if "@" in c["email"] and c["email"].rsplit("@", 1)[-1].casefold() == expected]
    email_domain_filter.__name__ = "email_domain_filter"
    return email_domain_filter

def create_pipeline(filters):
    from contactmanagercli.pipeline.processor import Pipeline
    return Pipeline(filters)
