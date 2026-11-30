class KeyValueStore:
    """In-memory key-value store for the merge conflict exercise."""

    def __init__(self):
        self.data = {}

    def set(self, key, value):
        self.data[key] = value

    def get(self, key):
        if key not in self.data:
            raise KeyError(key)
        return self.data[key]

    def delete(self, key):
        self.data.pop(key, None)
