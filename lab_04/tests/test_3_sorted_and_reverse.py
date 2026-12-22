import random

from algorithmpack import setgenerators, sort


def test_sorted_bubble():
    rng = random.Random(3000)
    for i in range(10):
        a1 = setgenerators.generate_sorted(0, 1_000_000, 100, rng.randint(0, 1_000_000))
        a2 = a1.copy()
    
        sort.bubble_sort(a1)
        assert a1 == a2

def test_sorted_quick():
    rng = random.Random(3000)
    for i in range(10):
        a1 = setgenerators.generate_sorted(0, 1_000_000, 100, rng.randint(0, 1_000_000))
        a2 = a1.copy()
    
        sort.quicksort(a1)
        assert a1 == a2

def test_reverse_bubble():
    rng = random.Random(3000)
    for i in range(10):
        a1 = setgenerators.generate_reverse(0, 1_000_000, 100, rng.randint(0, 1_000_000))
        a2 = a1.copy()
        a2.reverse()
    
        sort.bubble_sort(a1)
        assert a1 == a2

def test_reverse_quick():
    rng = random.Random(3000)
    for i in range(10):
        a1 = setgenerators.generate_reverse(0, 1_000_000, 100, rng.randint(0, 1_000_000))
        a2 = a1.copy()
        a2.reverse()
    
        sort.quicksort(a1)
        assert a1 == a2