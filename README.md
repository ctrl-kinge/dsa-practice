# dsa-practice

[![CI](https://github.com/ctrl-kinge/dsa-practice/actions/workflows/ci.yml/badge.svg)](https://github.com/ctrl-kinge/dsa-practice/actions/workflows/ci.yml)

Data structures & algorithms practice — every solution has a written
approach, complexity analysis, and tests. Weekend slot of a
daily-practice system. Polyglot: problems are solved in Python first,
then ported to C++ as language practice.

## Problems

| # | Problem | Topic | Approach | Time | Languages |
|---|---------|-------|----------|------|-----------|
| 001 | [Two Sum](solutions/p001_two_sum.py) | Arrays & Hashing | value→index hash map, single pass | O(n) | [Python](solutions/p001_two_sum.py) · [C++](cpp/p001_two_sum.cpp) |
| 002 | [Valid Anagram](solutions/p002_valid_anagram.py) | Arrays & Hashing | character frequency counting | O(n) | [Python](solutions/p002_valid_anagram.py) · [C++](cpp/p002_valid_anagram.cpp) |
| 003 | [Contains Duplicate](solutions/p003_contains_duplicate.py) | Arrays & Hashing | seen-set with early exit | O(n) | [Python](solutions/p003_contains_duplicate.py) · [C++](cpp/p003_contains_duplicate.cpp) |
| 004 | [Group Anagrams](solutions/p004_group_anagrams.py) | Arrays & Hashing | bucket by 26-char count key | O(n·k) | [Python](solutions/p004_group_anagrams.py) · [C++](cpp/p004_group_anagrams.cpp) |
| 005 | [Product of Array Except Self](solutions/p005_product_except_self.py) | Arrays & Hashing | prefix + suffix running products | O(n) | [Python](solutions/p005_product_except_self.py) |

## Running

Python:

```powershell
pip install -r requirements.txt
pytest -v
```

C++ (each file is self-contained with assert-based tests in `main`):

```bash
g++ -std=c++20 -Wall -Wextra -Werror -O2 -o p001 cpp/p001_two_sum.cpp && ./p001
```
