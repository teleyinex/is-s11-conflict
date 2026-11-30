from kv import KeyValueStore


def test_set_then_get_returns_value():
    store = KeyValueStore()
    store.set("language", "python")
    assert store.get("language") == "python"


def test_set_twice_keeps_last_value():
    store = KeyValueStore()
    store.set("language", "python")
    store.set("language", "rust")
    assert store.get("language") == "rust"


def test_delete_removes_key():
    store = KeyValueStore()
    store.set("language", "python")
    store.delete("language")
    assert "language" not in store.data
