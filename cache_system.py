import time

class Cache:
    def __init__(self):
        self.store = {}

    def get(self, key):
        return self.store.get(key)

    def set(self, key, value, ttl=5):
        self.store[key] = (value, time.time() + ttl)

    def cleanup(self):
        now = time.time()
        self.store = {
            k:v for k,v in self.store.items()
            if v[1] > now
        }

cache = Cache()

def heavy_computation(x):
    cached = cache.get(x)
    if cached:
        return cached[0]

    print("Computing...")
    time.sleep(2)
    result = x * x

    cache.set(x, result)
    return result

print(heavy_computation(4))
print(heavy_computation(4))
