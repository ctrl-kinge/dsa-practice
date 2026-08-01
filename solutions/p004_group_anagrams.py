"""004. Group Anagrams (LeetCode #49, Medium — Arrays & Hashing)

Problem: group a list of strings so that anagrams sit together.

Approach: two words are anagrams iff they share the same character
counts, so a 26-length count tuple is a canonical key that all anagrams
map to. Bucket the words in a dict keyed by that tuple in one pass.
Using the count tuple keeps key-building O(k); sorting each word instead
also works but costs O(k log k) per word.

Complexity: O(n * k) time, O(n * k) space — n words of length up to k.

Notes: the result's group order follows first appearance (dict preserves
insertion order); tests compare as sets-of-frozensets so order is
irrelevant to correctness.
"""
from collections import defaultdict


def group_anagrams(words: list[str]) -> list[list[str]]:
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
    for word in words:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())
