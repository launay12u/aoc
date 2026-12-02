from collections import Counter
from pathlib import Path
from math import prod

from utils.time_decorator import timer

PATH = Path(__file__).parent / "data.txt"

WAYPOINTS = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
START_POINT = 'r'

def parse_file() -> list[str]:
    with PATH.open() as file:
        return list(file.read().strip())

def distance(a: str, b: str) -> int:
    return (WAYPOINTS[b] - WAYPOINTS[a]) % len(WAYPOINTS) or len(WAYPOINTS)

def rearrange(program: list[str]) -> list[str]:
    return sorted(
        program,
        key=lambda color: distance(START_POINT, color),
        reverse=True
    )

@timer
def solve(should_rearrange:bool= False) -> int:
    program = parse_file()
    total_distance = 0
    position = START_POINT
    if should_rearrange:
        program = rearrange(program)
    for color in program:
        total_distance += distance(position,color)
        position = color
    return total_distance


def main() -> None:
    print("Part 1:")
    solve()
    print("Part 2:")
    solve(should_rearrange=True)

if __name__ == "__main__":
    main()