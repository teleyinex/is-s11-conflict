from kv import KeyValueStore


def test_get_missing_key_returns_default():
    store = KeyValueStore()
    assert store.get("missing", default=0) == 0


def test_get_existing_key_ignores_default():
    store = KeyValueStore()
    store.set("language", "python")
    assert store.get("language", default="none") == "python"
