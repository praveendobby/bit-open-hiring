# Capgemini Sparkathon India — Week 1 Baseline Results

**Student:** PRAVEEN M | **Register No:** 7376252AD280 | **Period:** 21.12.2026 – 26.12.2026

## Day 1–2 — Setup & Programming Baseline

- **Runtime:** Python `3.12.16` (CPython) on `Linux-6.18.65-x86_64-with-glibc2.39`
- **Version Control:** `git version 2.56.1` (`/usr/bin/git`)
- **Additional Tooling Verified:** `bash`, `node`
- Full output captured in [`environment_check.txt`](environment_check.txt) and [`test_output.txt`](test_output.txt).

## Day 3 — Variables, Data Types & Formatted I/O

| Variable | Value | Python Type |
|---|---|---|
| `student_name` | `'PRAVEEN M'` | `str` |
| `register_no` | `'7376252AD280'` | `str` |
| `completed_days` | `5` | `int` |
| `weekly_target_hours` | `7.5` | `float` |
| `is_pbl_student` | `True` | `bool` |
| `hours_per_day` | `1.5` | `float` |

Formatted output:  
`Student: PRAVEEN M (7376252AD280) | Days: 5 | Target Hours: 7.5 h (1.50 h/day) | PBL Track: True`

## Day 4 — Five Conditional & Loop Exercises (Approach & Complexity)

| # | Exercise Function | Approach | Verified Sample Output | Time / Space |
|---|---|---|---|---|
| 1 | `exercise_1_number_classifier(n)` | Handle `0` explicitly, then combine sign and parity (`n % 2`) | `-7 -> Negative Odd`, `0 -> Zero (Even)`, `12 -> Positive Even`, `25 -> Positive Odd` | O(1) / O(1) |
| 2 | `exercise_2_grade_calculator(score)` | Validate `[0, 100]` (`ValueError` otherwise), then chained thresholds | `95 -> O`, `82 -> A+`, `74 -> A`, `61 -> B+`, `50 -> B`, `42 -> U (Needs Improvement)` | O(1) / O(1) |
| 3 | `exercise_3_fizzbuzz(limit)` | Loop `1..limit`, check divisibility by `15` before `3` and `5` | `1, 2, Fizz, 4, Buzz, Fizz, 7, 8, Fizz, Buzz, 11, Fizz, 13, 14, FizzBuzz` | O(n) / O(n) |
| 4 | `exercise_4_is_prime(n)` | Reject `< 2` and evens > 2; test odd divisors while `d * d <= n` | `1 -> Not Prime`, `2 -> Prime`, `17 -> Prime`, `21 -> Not Prime`, `97 -> Prime`, `100 -> Not Prime` | O(√n) / O(1) |
| 5 | `exercise_5_fibonacci_sequence(terms)` | Iterative tuple swap `a, b = b, a + b` (avoids exponential recursion) | `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]` | O(n) / O(n) |

## Day 5 — Baseline Performance Benchmark & Automated Tests

- **Prime count in `[2, 10,000]`:** `1229` (exact match to π(10,000))
- **Measured wall time:** `3.441 ms` (single run on Linux `x86_64`, Python `3.12.16`)
- **Automated unit tests (`test_baseline.py`):** **7 / 7 PASSED** in `0.004 s` (covers normal cases and invalid-input exceptions).
