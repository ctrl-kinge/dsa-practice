"""001. Two Sum (LeetCode #1, Easy — Arrays & Hashing)

Problem: given a list of integers and a target, return the indices of the
two distinct elements that sum to the target.

Approach: single pass with a value→index hash map. For each element, check
whether its complement (target - value) was already seen. This trades O(n)
extra memory for dropping the brute-force O(n²) pair scan to O(n).

Complexity: O(n) time, O(n) space.

Notes: the map is checked BEFORE inserting the current element, which is
what prevents using the same element twice (e.g. target 8 with a single 4).
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for i, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], i]
        seen[value] = i
    raise ValueError("no two elements sum to target")
