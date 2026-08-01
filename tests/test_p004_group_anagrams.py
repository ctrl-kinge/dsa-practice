from solutions.p004_group_anagrams import group_anagrams


def _normalize(groups: list[list[str]]) -> set[frozenset[str]]:
    """Order-independent view: a set of groups, each a set of words."""
    return {frozenset(g) for g in groups}


def test_basic_grouping():
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert _normalize(result) == {
        frozenset({"eat", "tea", "ate"}),
        frozenset({"tan", "nat"}),
        frozenset({"bat"}),
    }


def test_empty_input():
    assert group_anagrams([]) == []


def test_single_empty_string():
    assert group_anagrams([""]) == [[""]]


def test_all_unique():
    result = group_anagrams(["abc", "def", "ghi"])
    assert _normalize(result) == {frozenset({"abc"}), frozenset({"def"}), frozenset({"ghi"})}


def test_all_anagrams_of_each_other():
    result = group_anagrams(["abc", "bca", "cab", "cba"])
    assert _normalize(result) == {frozenset({"abc", "bca", "cab", "cba"})}


def test_every_word_is_returned_once():
    words = ["a", "a", "b"]
    result = group_anagrams(words)
    assert sorted(w for group in result for w in group) == ["a", "a", "b"]
    assert _normalize(result) == {frozenset({"a"}), frozenset({"b"})}
