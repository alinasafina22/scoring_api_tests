import time

import redis

class RedisUnavailiableError(Exception):
    pass

SOCKET_TIMEOUT = 0.5
TRIES = 5
DEFAULT_DELAY = 0.5

class Storage:
    def __init__(self, host='localhost',
                 port=6379,
                 password=None,
                 socket_timeout=SOCKET_TIMEOUT,
                 tries=TRIES, delay=DEFAULT_DELAY):
        self.r = redis.Redis(host=host, port=port, password=password, socket_timeout=socket_timeout)
        self.tries = tries
        self.delay = delay
    def get(self, key: str) -> str:
        for _ in range(self.tries):
            try:
                return self.r.get(name=key)
            except Exception as e:
                time.sleep(self.delay)
        raise RedisUnavailiableError(f"Storage error")

    def cache_get(self, key: str) -> str:
        try:
            return self.r.get(name=key)
        except Exception:
            return None

    def cache_set(self, key: str, value: str, expire: int) -> None:
        self.r.set(name=key, value=value, ex=expire)


