// 004. Group Anagrams (LeetCode #49, Medium — Arrays & Hashing)
//
// C++ port of solutions/p004_group_anagrams.py — bucket words by a
// 26-length character-count key. Using std::map with the count array as
// the key gives ordered, comparable groups for free.
//
// Complexity: O(n * k) time, O(n * k) space.
//
// C++ notes (vs the Python version):
//   - std::array<int,26> is a value type with built-in ==/< , so it can
//     be a std::map key directly (a tuple key in Python)
//   - value-initialised `key{}` zeroes the counts

#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <string>
#include <vector>

std::vector<std::vector<std::string>> group_anagrams(const std::vector<std::string>& words) {
    std::map<std::array<int, 26>, std::vector<std::string>> groups;
    for (const auto& word : words) {
        std::array<int, 26> key{};
        for (char c : word) {
            key[c - 'a']++;
        }
        groups[key].push_back(word);
    }

    std::vector<std::vector<std::string>> result;
    for (auto& kv : groups) {
        result.push_back(kv.second);
    }
    return result;
}

int main() {
    // Sort within and across groups so comparison ignores order.
    auto normalize = [](std::vector<std::vector<std::string>> g) {
        for (auto& group : g) {
            std::sort(group.begin(), group.end());
        }
        std::sort(g.begin(), g.end());
        return g;
    };

    auto got = normalize(group_anagrams({"eat", "tea", "tan", "ate", "nat", "bat"}));
    auto want = normalize({{"ate", "eat", "tea"}, {"bat"}, {"nat", "tan"}});
    assert(got == want);

    assert(group_anagrams({}).empty());
    assert((group_anagrams({""}) == std::vector<std::vector<std::string>>{{""}}));

    std::cout << "p004_group_anagrams: all tests passed\n";
    return 0;
}
