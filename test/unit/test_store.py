import pytest
from random import randbytes, randint
from redis.exceptions import RedisError
from store import Storage, RedisUnavailiableError


class TestStore:
    @pytest.mark.parametrize("test_value", [(randbytes(100)),
                                            (randint(100, 1000))])
    def test_get(self, mocker, test_value):
        mocker.patch('store.redis.Redis.get', return_value=test_value)
        store = Storage()
        result = store.get('foo')
        assert result == test_value

    def test_get_exception(self, mocker):
        mocker.patch('store.redis.Redis.get', side_effect=RedisError)
        store = Storage()
        with pytest.raises(RedisUnavailiableError):
            store.get('foo')
    @pytest.mark.parametrize("test_value", [(randbytes(100)),
                                            (randint(100, 1000))])
    def test_cache_get(self, mocker, test_value):
        mocker.patch('store.redis.Redis.get', return_value=test_value)
        store = Storage()
        result = store.cache_get('foo')
        assert result == test_value

    def test_cache_get_exception(self, mocker):
        mocker.patch('store.redis.Redis.get', side_effect=RedisError)
        store = Storage()
        result = store.cache_get('foo')
        assert result is None




