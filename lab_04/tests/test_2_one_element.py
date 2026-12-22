import random

from algorithmpack import sort


def test_empty_bubble():
    rng = random.Random(2000)
    for i in range(10):
        r = rng.randint(0, 1_000_000)
        a = [r]

        sort.bubble_sort(a)
        assert a[0] == r

def test_empty_quick():
    rng = random.Random(2000)
    for i in range(10):
        r = rng.randint(0, 1_000_000)
        a = [r]

        sort.quicksort(a)
        assert a[0] == r