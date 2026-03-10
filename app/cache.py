import time

idem_cache = {}
cac_cache = {}

TTL = 60 * 60 * 24

def get_idem(key):
    data = idem_cache.get(key)

    if not data:
        return None

    value, ts = data

    if time.time() - ts > TTL:
        del idem_cache[key]
        return None

    return value


def set_idem(key, value):
    idem_cache[key] = (value, time.time())


def get_cac(user_id, date):
    return cac_cache.get((user_id, date), 0)


def add_cac(user_id, date, amount):
    key = (user_id, date)
    cac_cache[key] = cac_cache.get(key, 0) + amount