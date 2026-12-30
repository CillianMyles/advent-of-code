from pathlib import Path
from typing import Iterator, Tuple, List, Dict


_directory = Path(__file__).parent


_PATTERN = "roygbv"


def _value_at_index(index: int, start: int = 0):
    normalized = index % len(_PATTERN) + start
    value = _PATTERN[normalized]
    print(f"s: {start} - i: {index} - n: {normalized} - v: '{value}'")
    return value


def part_1(filename: str) -> int:
    # waypoints = _PATTERN * 10_000_000_000
    # start = 0
    distance = 1

    path = _directory / filename
    program = ""
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                program += line
    # print(f"waypoints: {len(waypoints)}")
    # print(f"program: {len(program)}")

    while program:
        # target = program[0]
        # current = waypoints[distance]
        # print(f"index: {distance}")
        # print(f"target: {target}")
        # print(f"current: {current}")
        if program[0] == _value_at_index(distance):
            # print(f"==")
            program = program[1:]
        # else:
        # print(f"!=")
        if program:
            distance += 1
    # print(f"distance: {distance}")

    return distance


def part_2(filename: str) -> int:
    return 0


def main():
    sample_1 = part_1("sample.input")
    print(f"Part 1 - Sample: {sample_1}")
    puzzle_1 = part_1("puzzle.input")
    print(f"Part 1 - Puzzle: {puzzle_1}")
    # sample_2 = part_2("sample.input")
    # print(f"Part 2 - Sample: {sample_2}")
    # puzzle_2 = part_2("puzzle.input")
    # print(f"Part 2 - Puzzle: {puzzle_2}")


if __name__ == "__main__":
    main()
