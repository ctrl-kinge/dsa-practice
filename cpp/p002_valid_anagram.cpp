// 002. Valid Anagram (LeetCode #242, Easy — Arrays & Hashing)
//
// C++ port of solutions/p002_valid_anagram.py — same frequency-count
// approach with the same length short-circuit.
//
// Complexity: O(n) time, O(k) space where k = distinct characters.
//
// C++ notes (vs the Python version):
//   - no Counter: an unordered_map<char, int> filled manually plays its
//     role; == on unordered_map compares contents, like dict equality
//   - one map + decrement is enough: after counting s, subtracting t's
//     characters must land every entry back on zero — a negative count
//     proves t has an extra character, so we can exit early
//   - std::string_view avoids copying the inputs

#include <cassert>
#include <iostream>
#include <string_view>
#include <unordered_map>

bool is_anagram(std::string_view s, std::string_view t) {
    if (s.size() != t.size()) {
        return false;
    }
    std::unordered_map<char, int> counts;
    for (char c : s) {
        ++counts[c];
    }
    for (char c : t) {
        if (--counts[c] < 0) {
            return false;
        }
    }
    return true;  // equal lengths + no negative count => all zeros
}

int main() {
    assert(is_anagram("anagram", "nagaram"));
    assert(!is_anagram("rat", "car"));
    assert(is_anagram("", ""));
    assert(!is_anagram("a", "ab"));            // length short-circuit
    assert(!is_anagram("aacc", "ccac"));       // same chars, different counts
    assert(is_anagram("listen", "silent"));
    assert(!is_anagram("aabb", "abcc"));       // t introduces a new char

    std::cout << "p002_valid_anagram: all tests passed\n";
    return 0;
}
