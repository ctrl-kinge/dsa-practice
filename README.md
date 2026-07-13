# dsa-practice

[![CI](https://github.com/ctrl-kinge/dsa-practice/actions/workflows/ci.yml/badge.svg)](https://github.com/ctrl-kinge/dsa-practice/actions/workflows/ci.yml)

Data structures & algorithms practice — every solution has a written
approach, complexity analysis, and a pytest suite. Weekend slot of a
daily-practice system.

## Problems

| # | Problem | Topic | Approach | Time |
|---|---------|-------|----------|------|
| 001 | [Two Sum](solutions/p001_two_sum.py) | Arrays & Hashing | value→index hash map, single pass | O(n) |
| 002 | [Valid Anagram](solutions/p002_valid_anagram.py) | Arrays & Hashing | character frequency counting | O(n) |

## Running

```powershell
pip install -r requirements.txt
pytest -v
```
