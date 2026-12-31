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


def _value_at_index(index: int, start: int = 0) -> str:
    normalized_index = index % len(_PATTERN) + start
    return _PATTERN[normalized_index]


def _mesure_distance(program: str, distance: int) -> int:
    while program:
        if program[0] == _value_at_index(distance):
            program = program[1:]
        if program:
            distance += 1

    return distance


def part_1(filename: str) -> int:
    start = 0
    distance = start + 1
    program = _read_program(filename)
    return _mesure_distance(program, distance)


def _maximize_program_distance(program: str) -> str:
    # todo ...
    return program


def part_2(filename: str) -> int:
    start = 0
    distance = start + 1
    program = _read_program(filename)
    program = _maximize_program_distance(program)
    return _mesure_distance(program, distance)


def _separator() -> None:
    print("=" * 22)


def main() -> None:
    _separator()
    print(f"Part 1 - Sample 1: {part_1('p1s1.input')}")
    print(f"Part 1 - Sample 2: {part_1('p1s2.input')}")
    print(f"Part 1 - Sample 3: {part_1('p1s3.input')}")
    print(f"Part 1 - Sample 4: {part_1('p1s4.input')}")
    _separator()
    print(f"Part 1 - Puzzle: {part_1('puzzle.input')}")
    _separator()
    print(f"Part 2 - Sample 1: {part_2('p2s1.input')}")
    print(f"Part 2 - Sample 2: {part_2('p2s2.input')}")
    print(f"Part 2 - Sample 3: {part_2('p2s3.input')}")
    print(f"Part 2 - Sample 4: {part_2('p2s4.input')}")
    _separator()
    print(f"Part 2 - Puzzle: {part_2('puzzle.input')}")
    _separator()


if __name__ == "__main__":
    main()
