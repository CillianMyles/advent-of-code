from pathlib import Path
from typing import Iterator, Tuple, List, Dict


_directory = Path(__file__).parent


_PATTERN = "roygbv"


def _read_program(filename: str) -> str:
    program = ""
    path = _directory / filename
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                program += line
    return program


def _value_at_index(index: int, start: int = 0):
    normalized = index % len(_PATTERN) + start
    value = _PATTERN[normalized]
    return value


def part_1(filename: str) -> int:
    start = 0
    distance = start + 1
    program = _read_program(filename)

    while program:
        if program[0] == _value_at_index(distance):
            program = program[1:]
        if program:
            distance += 1

    return distance


def part_2(filename: str) -> int:
    return 0


def main():
    p1s1 = part_1("sample1.input")
    print(f"Part 1 - Sample 1: {p1s1}")
    p1s2 = part_1("sample1.input")
    print(f"Part 1 - Sample 2: {p1s2}")
    p1s3 = part_1("sample1.input")
    print(f"Part 1 - Sample 3: {p1s3}")
    p1s4 = part_1("sample1.input")
    print(f"Part 1 - Sample 4: {p1s4}")
    puzzle_1 = part_1("puzzle.input")
    print(f"Part 1 - Puzzle: {puzzle_1}")
    # sample_2 = part_2("sample.input")
    # print(f"Part 2 - Sample: {sample_2}")
    # puzzle_2 = part_2("puzzle.input")
    # print(f"Part 2 - Puzzle: {puzzle_2}")


if __name__ == "__main__":
    main()
