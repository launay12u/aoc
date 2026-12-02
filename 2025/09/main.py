from collections import deque
from itertools import combinations
from pathlib import Path
import re
from string import printable
from typing import List, Tuple, Set
from utils.time_decorator import timer

PATH = Path(__file__).parent / "data.txt"


def parse_file(path: Path) -> list[tuple[int, int]]:
    positions = []
    with path.open() as file:
        for line in file:
            parsed_line = parse_line(line.strip())
            if parsed_line:
                positions.append(tuple(map(int, parsed_line)))
    return positions


def parse_line(line: str) -> list[str] | None:
    return line.split(',')
    


def area(pos1: tuple[int, int], pos2: tuple[int, int]) -> int:
    """
    Compute (abs(x1 - x2) + 1) * abs(y1 * y2) for two positions.

    Args:
        pos1: First position as (x, y)
        pos2: Second position as (x, y)

    Returns:
        Computed value as int
    """
    x1, y1 = pos1
    x2, y2 = pos2
    return (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)

@timer
def solve(with_edges: bool = False) -> int:
    positions = parse_file(PATH)
    n = len(positions)
    if with_edges: 
        edges = [sorted((positions[i], positions[i-1])) for i in range(n)]
        sizes = [(area(*sorted(c)),) + tuple(sorted(c)) for c in combinations(positions, 2)]
        
        edges.sort(reverse=True, key=lambda e: area(e[0], e[1]))
        sizes.sort(reverse=True)
        for size, (x1, y1), (x2, y2) in sizes:
            y1, y2 = sorted((y1, y2))
            if not any(
                (x4 > x1 and x3 < x2 and y4 > y1 and y3 < y2)
                for (x3, y3), (x4, y4) in edges
            ):
                return size
    return max(area(p1, p2) for p1, p2 in combinations(positions, 2))

def main() -> None:
    print("Part 1:")
    solve()
    print("Part 2:")
    solve(with_edges=True)

if __name__ == "__main__":
    main()
