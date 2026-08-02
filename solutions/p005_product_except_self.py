"""005. Product of Array Except Self (LeetCode #238, Medium — Arrays & Hashing)

Problem: answer[i] = product of every element except nums[i], without
division and in O(n).

Approach: two running-product passes. The first fills answer[i] with the
product of everything to the LEFT of i; the second walks right-to-left,
multiplying in a running product of everything to the RIGHT. Avoiding
division means input zeros need no special-casing.

Complexity: O(n) time, O(1) extra space (the output array aside).
"""


def product_except_self(nums: list[int]) -> list[int]:
    n = len(nums)
    answer = [1] * n

    prefix = 1
    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]

    return answer
