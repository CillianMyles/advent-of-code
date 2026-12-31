from main import part_1, part_2


def test_part_1_sample_input_1():
    input = "sample1.input"
    result = part_1(input)
    assert result == 16


def test_part_1_sample_input_2():
    input = "sample2.input"
    result = part_1(input)
    assert result == 11


def test_part_1_sample_input_3():
    input = "sample3.input"
    result = part_1(input)
    assert result == 30


def test_part_1_sample_input_4():
    input = "sample4.input"
    result = part_1(input)
    assert result == 35


def test_part_1_puzzle_input():
    input = "puzzle.input"
    result = part_1(input)
    assert result == 3798


def test_part_2_sample_input():
    input = "sample.input"
    result = part_2(input)
    assert result == -1


def test_part_2_puzzle_input():
    input = "puzzle.input"
    result = part_2(input)
    assert result == -1
