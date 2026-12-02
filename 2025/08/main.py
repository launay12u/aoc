from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

from utils.time_decorator import timer

PATH = Path(__file__).parent / "data.txt"
SPLITER = '^'
START = 'S'

@dataclass
class Position:
    x: int
    y: int
    z: int

def parse_file(path: Path) -> list[list[Position]]:
    positions = []
    with path.open() as file:
        for line in file:
            parsed_line = parse_line(line.strip())
            if parsed_line:
                positions.append(Position(*map(int, parsed_line)))
    return positions


def parse_line(line: str) -> list[str] | None:
    return line.split(',')


def distance(a: Position, b: Position) -> int:
    dx = a.x - b.x
    dy = a.y - b.y
    dz = a.z - b.z
    return dx*dx + dy*dy + dz*dz



def find(a: int, parent: list[int]) -> int:
    while parent[a] != a:
        parent[a] = parent[parent[a]]  # path compression
        a = parent[a]
    return a


def union(a: int, b: int, parent: list[int], size: list[int]) -> None:
    ra, rb = find(a, parent), find(b, parent)
    if ra == rb:
        return  # already in the same set
    if size[ra] < size[rb]:
        ra, rb = rb, ra  # attach smaller tree to larger
    parent[rb] = ra
    size[ra] += size[rb]

def compute_k_closest_components(positions: list[Position], k: int) -> int:
    n = len(positions)

    # Compute all pairwise distances and store with indices
    pairs = [(distance(positions[i], positions[j]), i, j)
             for i, j in combinations(range(n), 2)]
    pairs.sort(key=lambda x: x[0])  # sort pairs by ascending distance

    parent = list(range(n))
    size = [1] * n
        # Connect the k closest pairs
    for _, i, j in pairs[:k]:
        union(i, j, parent, size) # update the size
    sizes = sorted(size, reverse=True)
    return sizes[0] * sizes[1] * sizes[2]

def compute_last_connection_x_product(positions: list[Position]) -> int:
    n = len(positions)

    # Compute all pairwise distances
    pairs = [(distance(positions[i], positions[j]), i, j)
             for i, j in combinations(range(n), 2)]
    pairs.sort(key=lambda x: x[0])  # sort ascending

    # Initialize union-find
    parent = list(range(n))
    size = [1] * n
    components = n  # initially each point is its own component

    # Connect pairs until all points are in one component
    for _, i, j in pairs:
        root_i, root_j = find(i, parent), find(j, parent)
        if root_i != root_j:
            # Keep track of last two boxes merged
            last_i, last_j = i, j
            union(i, j, parent, size)
            components -= 1
            if components == 1:
                # All boxes are now connected
                return positions[last_i].x * positions[last_j].x

@timer
def solve(connections: int | None) -> int:
    positions = parse_file(PATH)
    if connections:
        return compute_k_closest_components(positions, connections)
    return compute_last_connection_x_product(positions)

def main() -> None:
    print("Part 1:")
    solve(connections=1000)
    print("Part 2:")
    solve(None)

if __name__ == "__main__":
    main()
