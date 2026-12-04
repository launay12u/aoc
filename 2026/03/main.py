from itertools import combinations
from pathlib import Path

from utils.time_decorator import timer

PATH = Path(__file__).parent / "data.txt"


def parse_file() -> list[list[str]]:
    with PATH.open() as file:
        return [list(line) for line in file.read().splitlines()]


def count_square(tree_positions: list[tuple[int, int]], rotated: bool = False) -> int:
    squares = 0
    points = set(tree_positions)
    if rotated:
        for (x1, y1), (x2, y2) in combinations(points, 2):
            dx = x2 - x1
            dy = y2 - y1

            x3, y3 = x1 + x2 - dy, y1 + y2 + dx
            x4, y4 = x1 + x2 + dy, y1 + y2 - dx

            if x3 % 2 or y3 % 2 or x4 % 2 or y4 % 2:
                continue

            if (x3 // 2, y3 // 2) in points and (x4 // 2, y4 // 2) in points:
                squares += 1

        return squares // 2
    else:
        for r1, c1 in points:
            for r2, c2 in points:
                if (
                    r2 > r1
                    and c2 > c1
                    and (
                        (r1, c2) in points and (r2, c1) in points and r2 - r1 == c2 - c1
                    )
                ):
                    squares += 1
    return squares


@timer
def solve(rotated: bool = False) -> int:
    map = parse_file()
    tree_positions = [
        (row, col)
        for row, line in enumerate(map)
        for col, value in enumerate(line)
        if value == "#"
    ]
    return count_square(tree_positions, rotated)


def main() -> None:
    print("Part 1:")
    solve()
    print("Part 2:")
    solve(rotated=True)


if __name__ == "__main__":
    main()
