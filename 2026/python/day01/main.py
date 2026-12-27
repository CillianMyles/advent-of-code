from pathlib import Path
from typing import Iterator, Tuple, List, Dict


_directory = Path(__file__).parent


def _read_lines(filename: str) -> Iterator[str]:
    path = _directory / filename
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield line


def part_1(filename: str) -> int:
    ids = {}
    for id in _read_lines(filename):
        print(id)
        if id not in ids:
            ids[id] = 0
        ids[id] = ids[id] + 1
    print(ids)
    sorted_ids = {
        k: v for k, v in sorted(ids.items(), key=lambda item: item[1], reverse=True)
    }
    print(sorted_ids)
    top_ids = list(sorted_ids.keys())[:3]
    print(top_ids)
    product = 1
    for id in top_ids:
        product = int(id) * product
    return product


def part_2(filename: str) -> int:
    ids = {}
    for id in _read_lines(filename):
        print(id)
        if id not in ids:
            ids[id] = 0
        ids[id] = ids[id] + 1
    print(ids)
    sorted_ids = {k: v for k, v in sorted(ids.items(), key=lambda item: item[1])}
    print(sorted_ids)
    top_ids = list(sorted_ids.keys())[:3]
    print(top_ids)
    product = 1
    for id in top_ids:
        product = int(id) * product
    return product


def main():
    p1_sample = part_1("sample.input")
    print(f"Part 1 - Sample: {p1_sample}")
    p1_puzzle = part_1("puzzle.input")
    print(f"Part 1 - Puzzle: {p1_puzzle}")
    p2_sample = part_2("sample.input")
    print(f"Part 2 - Sample: {p2_sample}")
    p2_puzzle = part_2("puzzle.input")
    print(f"Part 2 - Puzzle: {p2_puzzle}")


if __name__ == "__main__":
    main()
