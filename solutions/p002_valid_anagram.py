"""002. Valid Anagram (LeetCode #242, Easy — Arrays & Hashing)

Problem: are two strings anagrams of each other (same characters, same
counts)?

Approach: compare character frequency counts. Counter builds both maps in
one pass each; equality comparison is O(k) over distinct characters.
Sorting both strings also works but costs O(n log n).

Complexity: O(n) time, O(k) space where k = distinct characters.

Notes: the length short-circuit isn't required for correctness (the
Counter comparison covers it) but skips building maps for the common
mismatch case.
"""
from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)
