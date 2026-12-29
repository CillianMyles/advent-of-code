from pathlib import Path
from typing import Iterator, Tuple, List, Dict


_directory = Path(__file__).parent


def part_1(filename: str) -> int:
    return 0


def part_2(filename: str) -> int:
    return 0


def main():
    sample_1 = part_1("sample.input")
    print(f"Part 1 - Sample: {sample_1}")
    puzzle_1 = part_1("puzzle.input")
    print(f"Part 1 - Puzzle: {puzzle_1}")
    sample_2 = part_2("sample.input")
    print(f"Part 2 - Sample: {sample_2}")
    puzzle_2 = part_2("puzzle.input")
    print(f"Part 2 - Puzzle: {puzzle_2}")


if __name__ == "__main__":
    main()
