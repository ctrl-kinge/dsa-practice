from solutions.p002_valid_anagram import is_anagram


def test_simple_anagram():
    assert is_anagram("anagram", "nagaram") is True

def test_not_anagram():
    assert is_anagram("rat", "car") is False

def test_different_lengths():
    assert is_anagram("ab", "abc") is False

def test_same_letters_different_counts():
    assert is_anagram("aabb", "abbb") is False

def test_empty_strings():
    assert is_anagram("", "") is True

def test_unicode():
    assert is_anagram("héllo", "olléh") is True
