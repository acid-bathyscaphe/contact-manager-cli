class Pipeline:
    def __init__(self, filters=None):
        self.filters = list(filters) if filters else []

    def add_filter(self, filter_func):
        self.filters.append(filter_func)

    def process(self, contacts):
        result = list(contacts)

        for filter_func in self.filters:
            result = filter_func(result)

        return result

    def __len__(self):
        return len(self.filters)

    def __iter__(self):
        return iter(self.filters)
