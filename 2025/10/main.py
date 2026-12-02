from itertools import combinations
from pathlib import Path
from dataclasses import dataclass
import re
from utils.time_decorator import timer
from unittest.mock import patch

filename = "data.txt"

def get_path() -> Path:
    return Path(__file__).parent / filename

line_regex = re.compile(r'^\[([\.#]+)\] ((?:\([0-9,]+\) )+){([0-9,]+)}$')


@dataclass
class Problem:
    leds: list[bool]
    buttons: list[tuple[int, int]]
    joltage_requirement: list[int]

    @classmethod
    def from_line(cls, line: str) -> "Problem":
        match = line_regex.match(line)
        if match is None:
            raise ValueError(f"Invalid line format: {line}")
        groups = match.groups()
        leds = [c == '#' for c in groups[0]]
        buttons = [
            tuple(int(x) for x in button[1:-1].split(',') if x)
            for button in groups[1].strip().split(' ')
        ]
        joltage_requirement = [int(x) for x in groups[2].split(',')]
        return cls(leds, buttons, joltage_requirement)


def parse_file() -> list[Problem]:
    with get_path().open() as f:
        return [Problem.from_line(line.strip()) for line in f if line.strip()]

def press(button: tuple[int, int], lights: list[bool]) -> list[bool]:
    return [not v if i in button else v for i, v in enumerate(lights)]

def press_buttons(buttons_combination: list[tuple[int, int]], lights: list[bool]) -> list[bool]:
    for button in buttons_combination:
        lights = press(button, lights)
    return lights

def find_minimal(problem: Problem) -> int:
    buttons = problem.buttons
    lights = [False] * len(problem.leds)
    for button_count in range(1, len(buttons) + 1):
        buttons_combinations = combinations(buttons, button_count)
        for buttons_combination in buttons_combinations:
            if press_buttons(buttons_combination, lights) == problem.leds:
                return button_count

@timer
def solve(part_2=False) -> int:
    problems = parse_file()
    if part_2:
        return 0
    return sum(map(find_minimal, problems))


def main() -> None:
    print("Part 1:")
    solve()
    print("Part 2:")
    print("Not Implemented Yet")


if __name__ == "__main__":
    main()

def test_example():
    with patch(__name__ + ".filename", "example.txt"):
        assert solve() == 7
        assert solve(part_2=True) == 33
