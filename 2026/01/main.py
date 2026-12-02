from collections import Counter
from math import prod
from pathlib import Path

from utils.time_decorator import timer

PATH = Path(__file__).parent / "data.txt"

COUNT_COMMON = 3

def parse_file() -> list[int]:
    with PATH.open() as file:
        return [int(line[:-1]) for line in file]

@timer
def solve(last: bool = False) -> int:
    counts = Counter(parse_file())
    selected = (
        counts.most_common()[-COUNT_COMMON:]
        if last
        else counts.most_common(COUNT_COMMON)
    )

    ids = [id for id, _ in selected]
    return prod(ids)


def main() -> None:
    print("Part 1:")
    solve()
    print("Part 2:")
    solve(last=True)

if __name__ == "__main__":
    main()