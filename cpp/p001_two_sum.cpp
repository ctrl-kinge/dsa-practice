// 001. Two Sum (LeetCode #1, Easy — Arrays & Hashing)
//
// C++ port of solutions/p001_two_sum.py — same single-pass hash-map
// approach: check for the complement BEFORE inserting the current
// element, which prevents using the same element twice.
//
// Complexity: O(n) time, O(n) space.
//
// C++ notes (vs the Python version):
//   - unordered_map is the dict equivalent; .find()/.end() instead of `in`
//   - throwing std::invalid_argument mirrors raising ValueError
//   - std::vector<int> instead of list[int]

#include <cassert>
#include <iostream>
#include <stdexcept>
#include <unordered_map>
#include <vector>

std::vector<int> two_sum(const std::vector<int>& nums, int target) {
    std::unordered_map<int, int> seen;  // value -> index
    for (int i = 0; i < static_cast<int>(nums.size()); ++i) {
        const int complement = target - nums[i];
        auto it = seen.find(complement);
        if (it != seen.end()) {
            return {it->second, i};
        }
        seen[nums[i]] = i;
    }
    throw std::invalid_argument("no two elements sum to target");
}

int main() {
    using V = std::vector<int>;

    assert((two_sum({2, 7, 11, 15}, 9) == V{0, 1}));
    assert((two_sum({3, 2, 4}, 6) == V{1, 2}));
    assert((two_sum({3, 3}, 6) == V{0, 1}));
    assert((two_sum({-1, -2, -3, -4, -5}, -8) == V{2, 4}));
    assert((two_sum({4, 3, 5}, 8) == V{1, 2}));  // must not reuse the single 4

    bool threw = false;
    try {
        two_sum({1, 2, 3}, 100);
    } catch (const std::invalid_argument&) {
        threw = true;
    }
    assert(threw);

    std::cout << "p001_two_sum: all tests passed\n";
    return 0;
}
