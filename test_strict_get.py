import pytest

from kv import KeyValueStore


def test_get_missing_key_raises_key_error():
    store = KeyValueStore()
    with pytest.raises(KeyError):
        store.get("missing")


def test_get_deleted_key_raises_key_error():
    store = KeyValueStore()
    store.set("language", "python")
    store.delete("language")
    with pytest.raises(KeyError):
        store.get("language")
