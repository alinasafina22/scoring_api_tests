from datetime import datetime

import pytest

from scoring import get_interests, get_score
from store import Storage


class TestScoring:
    @pytest.mark.parametrize(
        "store, phone, email, birthday, gender, first_name, last_name, expected_value",
        [
            ("5.0", None, None, None, None, None, None, 5.0),
            (None, "79177989959", None, None, None, None, None, 1.5),
            (None, "79177989959", "test@otus.ru", None, None, None, None, 3.0),
            (None, None, None, datetime(1999, 1, 1), 1, None, None, 1.5),
            (None, None, None, None, None, "alina", "zhark", 0.5),
            (None, "79177989959", "test@otus.ru", datetime(1999, 1, 1), 1, "alina", "zhark", 5.0),
            (None, "79177989959", "test@otus.ru", datetime(1999, 1, 1), None, None, None, 3.0),
            (None, "79177989959", "test@otus.ru", None, None, "alina", None, 3.0),
        ]
    )
    def test_get_score(self, mocker, store, phone, email, birthday, gender, first_name, last_name, expected_value):
        mocker.patch.object(Storage,"cache_get", return_value=store)
        store = Storage()
        result = get_score(store, phone, email, birthday, gender, first_name, last_name)
        assert result == expected_value

    def test_get_interests(self, mocker):
        mocker.patch.object(Storage,"get", return_value='{"test": "test"}')
        store = Storage()
        result = get_interests(store, "test")
        assert result == {"test": "test"}

    def test_get_interests_with_none(self, mocker):
        mocker.patch.object(Storage,"get", return_value=None)
        store = Storage()
        result = get_interests(store, "test")
        assert result == []