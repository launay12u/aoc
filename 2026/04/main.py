from operator import contains
from pathlib import Path

from utils.time_decorator import timer

PATH = Path(__file__).parent / "data.txt"


def parse_file(remove_whitespace: bool = False) -> list[list[str]]:
    with PATH.open() as file:
        if remove_whitespace:
            return [list(file.read().replace('\n', ''))]
        else :
            return [list(line) for line in file.read().splitlines()]


def guess_seq_len(barcode: list[str]) -> int:
    letters = set(barcode) - {"?"}
    if len(letters) <= 1:
        return 1
    for size in range(1, len(barcode) + 1):
        pattern = [set() for _ in range(size)]

        for i, char in enumerate(barcode):
            if char != "?":
                pattern[i % size].add(char)

        if all(len(letters) <= 1 for letters in pattern):
            return size

    return len(barcode)


@timer
def solve(remove_whitespace: bool = False) -> int:
    result = 0
    barcodes = parse_file(remove_whitespace)
    for barcode in barcodes:
        result += guess_seq_len(barcode)
    return result


def main() -> None:
    print("Part 1:")
    solve()
    print("Part 2:")
    solve(remove_whitespace=True)


if __name__ == "__main__":
    main()
