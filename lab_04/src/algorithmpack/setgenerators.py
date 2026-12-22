import math
import random


def generate_random(min_value: int, max_value: int, count: int, seed: int | None = None) -> list[int]:
    rng = random.Random(seed)
    l: list[int] = []

    for i in range(count):
        l.append(rng.randint(min_value, max_value))

    return l

def generate_sorted(min_value: int, max_value: int, count: int, seed: int | None = None) -> list[int]:
    l = generate_random(min_value, max_value, count, seed)
    l.sort()

    return l

def generate_reverse(min_value: int, max_value: int, count: int, seed: int | None = None) -> list[int]:
    l = generate_random(min_value, max_value, count, seed)
    l.sort(reverse=True)

    return l

def generate_almost_sorted(min_value: int, max_value: int, count: int, seed: int | None = None) -> list[int]:
    rng = random.Random(seed)
    l: list[int] = []
    
    for i in range(count):
        l.append(rng.randint(min_value, max_value))

    l.sort()
    for i in range(count):
        a = rng.randint(1, 5)
        if(a == 1) and (i > 0):
            l[i - 1], l[i] = l[i], l[i - 1]
        elif(a == 2) and (i < count - 1):
            l[i], l[i + 1] = l[i + 1], l[i]
    
    return l

def generate_many_duplicates(min_value: int, max_value: int, count: int, seed: int | None = None) -> list[int]:
    rng = random.Random(seed)
    pool: list[int] = []
    num_in_pool = rng.randint(max(1, math.floor(count / 5)), max(1, math.ceil(count / 4)))
    for i in range(num_in_pool):
        pool.append(rng.randint(min_value, max_value))

    l: list[int] = []
    for i in range(count):
        l.append(pool[rng.randint(0, num_in_pool - 1)])

    return l