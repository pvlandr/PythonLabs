import random
import sys
import time
from collections.abc import Callable

from algorithmpack import setgenerators, sort

sorter = Callable[[list[int]], None]
set_generator = Callable[[int, int, int, int | None], list[int]]
generators: list[set_generator] = [
    setgenerators.generate_random,
    setgenerators.generate_sorted,
    setgenerators.generate_reverse,
    setgenerators.generate_almost_sorted,
    setgenerators.generate_many_duplicates
]
lengths = [100, 1_000, 10_000]

def benchmark_sort(
        sort: sorter,
        set_generators: list[set_generator],
        lengths: list[int],
        min_value: int,
        max_value: int,
        repeats: int,
        seed: int | None = None):
    header = "||"
    sep = "|-|"
    for l in lengths:
        header += f"{l}|"
        sep += "-|"
    lines = [header, sep]

    rng = random.Random(seed)

    for generator in set_generators:
        line = f"|`{generator.__name__}`|"

        for l in lengths:
            t = 0

            for i in range(repeats):
                values = generator(min_value, max_value, l, rng.randint(0, 1_000_000))

                start = time.perf_counter()
                sort(values)
                end = time.perf_counter()
                t += end - start

            line += f"{t / repeats}|"

        lines.append(line)

    return "\n".join(lines)

def benchmark_all():
    lines: list[str] = []
    sorts: list[sorter] = [sort.bubble_sort, sort.quicksort]

    for s in sorts:
        lines.append(f"# `{s.__name__}`")
        lines.append(benchmark_sort(s, generators, lengths, -1_000_000, 1_000_000, random.randint(0, 1_000_000)))
        lines.append("")

    print("\n".join(lines))

if(__name__ == "__main__"):
    sys.setrecursionlimit(1000000)
    benchmark_all()