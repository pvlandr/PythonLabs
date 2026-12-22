import random

from algorithmpack import setgenerators


def test_deterministic_random():
    rng = random.Random(6000)
    for i in range(10):
        seed = rng.randint(0, 1_000_000)
        a1 = setgenerators.generate_random(0, 1_000_000, 100, seed)
        a2 = setgenerators.generate_random(0, 1_000_000, 100, seed)

        assert a1 == a2

def test_deterministic_sorted():
    rng = random.Random(6000)
    for i in range(10):
        seed = rng.randint(0, 1_000_000)
        a1 = setgenerators.generate_sorted(0, 1_000_000, 100, seed)
        a2 = setgenerators.generate_sorted(0, 1_000_000, 100, seed)

        assert a1 == a2
        
def test_deterministic_reverse():
    rng = random.Random(6000)
    for i in range(10):
        seed = rng.randint(0, 1_000_000)
        a1 = setgenerators.generate_reverse(0, 1_000_000, 100, seed)
        a2 = setgenerators.generate_reverse(0, 1_000_000, 100, seed)

        assert a1 == a2
        
def test_deterministic_almost_sorted():
    rng = random.Random(6000)
    for i in range(10):
        seed = rng.randint(0, 1_000_000)
        a1 = setgenerators.generate_almost_sorted(0, 1_000_000, 100, seed)
        a2 = setgenerators.generate_almost_sorted(0, 1_000_000, 100, seed)

        assert a1 == a2
        
def test_deterministic_many_duplicates():
    rng = random.Random(6000)
    for i in range(10):
        seed = rng.randint(0, 1_000_000)
        a1 = setgenerators.generate_many_duplicates(0, 1_000_000, 100, seed)
        a2 = setgenerators.generate_many_duplicates(0, 1_000_000, 100, seed)

        assert a1 == a2