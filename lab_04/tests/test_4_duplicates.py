import random

from algorithmpack import setgenerators, sort


def test_sorted_bubble():
    rng = random.Random(4000)
    for i in range(10):
        a1 = setgenerators.generate_many_duplicates(0, 1_000_000, 100, rng.randint(0, 1_000_000))
        a2 = a1.copy()
        a2.sort()
    
        sort.bubble_sort(a1)
        assert a1 == a2

def test_sorted_quick():
    rng = random.Random(4000)
    for i in range(10):
        a1 = setgenerators.generate_many_duplicates(0, 1_000_000, 100, rng.randint(0, 1_000_000))
        a2 = a1.copy()
        a2.sort()
    
        sort.quicksort(a1)
        assert a1 == a2