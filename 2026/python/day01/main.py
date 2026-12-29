from math import prod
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


def _count_id_occurances(data: Iterator[str]) -> Dict[str, int]:
    ids = {}
    for id in data:
        if id not in ids:
            ids[id] = 0
        ids[id] = ids[id] + 1
    return ids


def _frequent_ids(
    ids: Dict[str, int],
    most: bool = True,
    count: int = 3,
) -> List[int]:
    sorted_ids = {
        key: value
        for key, value in sorted(
            ids.items(),
            key=lambda item: item[1],
            reverse=most,
        )
    }
    frequent_ids = list(sorted_ids.keys())[:count]
    return [int(id) for id in frequent_ids]


def part_1(filename: str) -> int:
    lines = _read_lines(filename)
    ids = _count_id_occurances(lines)
    top_ids = _frequent_ids(ids, most=True)
    return prod(top_ids)


def part_2(filename: str) -> int:
    lines = _read_lines(filename)
    ids = _count_id_occurances(lines)
    bottom_ids = _frequent_ids(ids, most=False)
    return prod(bottom_ids)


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
