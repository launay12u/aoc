from pathlib import Path
from utils.time_decorator import timer
from unittest.mock import patch

filename = "data.txt"

def get_path() -> Path:
    return Path(__file__).parent / filename

def parse_file() -> list[tuple[str, set[str]]]:
    with open(get_path(), "r") as f:
        parsed_lines = [parse_line(line.strip()) for line in f.read().splitlines()]
    return parsed_lines

def parse_line(line: str) -> tuple[str, set[str]]:
    return line.split(": ")[0], set(line.split(": ")[1].split(" "))

@timer
def solve(part_2=False) -> int:
    inputs = parse_file()
    # start = None
    # for values in inputs:
    #     if values[0] == "you":
    #         start = values
    # print(start)
    
    if part_2:
        return 0
    return 0


def main() -> None:
    print("Part 1:")
    solve()
    print("Part 2:")
    solve(part_2=True)


if __name__ == "__main__":
    main()

def test_example():
    with patch(__name__ + ".filename", "example.txt"):
        assert solve() == 5
        # assert solve(part_2=True) == 33
