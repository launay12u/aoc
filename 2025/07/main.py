from collections import Counter
from pathlib import Path

from utils.time_decorator import timer

PATH = Path(__file__).parent / "data.txt"
SPLITER = '^'
START = 'S'


def parse_file(path: Path) -> list[list[str]]:
    rows = []
    with path.open() as file:
        for line in file:
            parsed_line = parse_line(line.strip())
            if parsed_line:
                rows.append(parsed_line)
    return rows


def parse_line(line: str) -> list[str] | None:
    parsed_line = []
    if all(char == '.' for char in line):
        return
    else:
        for char in line:
            parsed_line.append(char)
    return parsed_line

@timer
def solve(multiple_timeline=False) -> int:
    total = 0
    rows = parse_file(PATH)
    index_start = rows[0].index(START)
    if not multiple_timeline:
        index_beam = set()
        index_beam.add(index_start)
        for row in rows[1:]:
            for beam in tuple(index_beam):
                if row[beam] == SPLITER:
                    index_beam.remove(beam)
                    index_beam.add(beam - 1)
                    index_beam.add(beam + 1)
                    total += 1
    else:
        beams = Counter({index_start: 1})
        for row in rows[1:]:
            new_beams = Counter()
            for index,counter  in beams.items():
                if row[index] == SPLITER:
                    new_beams[index - 1] += counter
                    new_beams[index + 1] += counter
                else:
                    new_beams[index] += counter
            beams = new_beams
        total = sum(beams.values())

    return total



def main() -> None:
    print("Result 1:")
    print(solve())
    print("Result 2:")
    print(solve(multiple_timeline=True))

if __name__ == "__main__":
    main()
