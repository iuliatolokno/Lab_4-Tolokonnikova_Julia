import random

def gen_random(n, seed=None):
    random.seed(seed)
    result = []
    for i in range(n):
        result.append(random.randint(-100, 100))
    return result
def gen_sorted(n, seed=None):
    return list(range(n))
def gen_reverse(n, seed=None):
    result = list(range(n))
    result.reverse()
    return result
def gen_almost_sorted(n, seed=None):
    random.seed(seed)
    result = list(range(n))
    for i in range(n // 10):  
        a = random.randint(0, n - 1)
        b = random.randint(0, n - 1)
        result[a], result[b] = result[b], result[a]
    return result
def gen_duplicates(n, seed=None):
    random.seed(seed)
    result = []
    for i in range(n):
        result.append(random.randint(0, 5))
    return result
