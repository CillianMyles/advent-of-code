from main import part_1, part_2


def test_part_1_sample_input_1():
    input = "p1s1.input"
    result = part_1(input)
    assert result == 16


def test_part_1_sample_input_2():
    input = "p1s2.input"
    result = part_1(input)
    assert result == 11


def test_part_1_sample_input_3():
    input = "p1s3.input"
    result = part_1(input)
    assert result == 30


def test_part_1_sample_input_4():
    input = "p1s4.input"
    result = part_1(input)
    assert result == 35


def test_part_1_puzzle_input():
    input = "puzzle.input"
    result = part_1(input)
    assert result == 3798


def test_part_1_sample_input_1():
    input = "p2s1.input"
    result = part_1(input)
    assert result == 32


def test_part_1_sample_input_2():
    input = "p2s2.input"
    result = part_1(input)
    assert result == 33


def test_part_1_sample_input_3():
    input = "p2s3.input"
    result = part_1(input)
    assert result == 55


def test_part_1_sample_input_4():
    input = "p2s4.input"
    result = part_1(input)
    assert result == 103


def test_part_2_puzzle_input():
    input = "puzzle.input"
    result = part_2(input)
    assert result == -1
