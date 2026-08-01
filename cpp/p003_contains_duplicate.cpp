// 003. Contains Duplicate (LeetCode #217, Easy — Arrays & Hashing)
//
// C++ port of solutions/p003_contains_duplicate.py — same seen-set with
// early exit: the first value already in the set proves a duplicate.
//
// Complexity: O(n) time, O(n) space.
//
// C++ notes (vs the Python version):
//   - std::unordered_set is the `set` equivalent; .insert() returns a
//     pair whose .second is false when the element was already present,
//     so one call both checks and inserts
//   - std::vector<int> instead of list[int]

#include <cassert>
#include <iostream>
#include <unordered_set>
#include <vector>

bool contains_duplicate(const std::vector<int>& nums) {
    std::unordered_set<int> seen;
    for (int n : nums) {
        if (!seen.insert(n).second) {
            return true;
        }
    }
    return false;
}

int main() {
    assert(contains_duplicate({1, 2, 3, 1}));
    assert(!contains_duplicate({1, 2, 3, 4}));
    assert(contains_duplicate({1, 1, 1, 3, 3, 4, 3, 2, 4, 2}));
    assert(!contains_duplicate({}));
    assert(!contains_duplicate({7}));
    assert(contains_duplicate({-1, 0, 1, -1}));
    assert(contains_duplicate({5, 5}));

    std::cout << "p003_contains_duplicate: all tests passed\n";
    return 0;
}
