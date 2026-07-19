"""003. Contains Duplicate (LeetCode #217, Easy — Arrays & Hashing)

Problem: does the list contain any value more than once?

Approach: walk the list once, keeping a set of values seen so far; the
first value already in the set proves a duplicate. Early exit means the
best case (duplicate near the front) touches almost nothing, unlike
`len(set(nums)) != len(nums)` which always materialises the whole set.

Complexity: O(n) time, O(n) space.

Notes: sorting instead gives O(1) extra space at O(n log n) time — the
classic time/space trade for this problem.
"""


def contains_duplicate(nums: list[int]) -> bool:
    seen: set[int] = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False
