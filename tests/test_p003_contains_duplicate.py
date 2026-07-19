from solutions.p003_contains_duplicate import contains_duplicate


def test_has_duplicate():
    assert contains_duplicate([1, 2, 3, 1]) is True


def test_all_unique():
    assert contains_duplicate([1, 2, 3, 4]) is False


def test_many_duplicates():
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True


def test_empty_list():
    assert contains_duplicate([]) is False


def test_single_element():
    assert contains_duplicate([7]) is False


def test_negative_and_zero():
    assert contains_duplicate([-1, 0, 1, -1]) is True


def test_duplicate_at_front_and_back():
    assert contains_duplicate([5, 5]) is True
    assert contains_duplicate([1, 2, 3, 4, 5, 6, 7, 1]) is True
