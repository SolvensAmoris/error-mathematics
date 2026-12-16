from src.solution import total


def test_empty_sequence_returns_zero():
    assert total([]) == 0


def test_single_value():
    assert total([4]) == 4


def test_multiple_values():
    assert total([2, 3, 5]) == 10


def test_negative_and_positive_values():
    assert total([-2, 2]) == 0
