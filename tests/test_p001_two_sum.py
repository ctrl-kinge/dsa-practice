import pytest

from solutions.p001_two_sum import two_sum


def test_example_case():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]

def test_target_uses_later_elements():
    assert two_sum([3, 2, 4], 6) == [1, 2]

def test_duplicate_values():
    assert two_sum([3, 3], 6) == [0, 1]

def test_negative_numbers():
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]

def test_no_solution_raises():
    with pytest.raises(ValueError):
        two_sum([1, 2, 3], 100)

def test_does_not_use_same_element_twice():
    # target 8 = 4+4 but only one 4 exists; valid answer is 3+5
    assert two_sum([4, 3, 5], 8) == [1, 2]
