from main import part_1, part_2


def test_part_1_sample_input():
    input = "sample.input"
    result = part_1(input)
    assert result == 186276


def test_part_1_puzzle_input():
    input = "puzzle.input"
    result = part_1(input)
    assert result == 125968030


def test_part_2_sample_input():
    input = "sample.input"
    result = part_2(input)
    assert result == 193050


def test_part_2_puzzle_input():
    input = "puzzle.input"
    result = part_2(input)
    assert result == 40129375
