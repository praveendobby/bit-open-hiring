# Fractal Analytics — Week 1 Baseline Results

**Student:** PRAVEEN M | **Register No:** 7376252AD280 | **Period:** 21.12.2026 – 26.12.2026

## Day 1 — Python, Logic & Data Literacy Self-Check

*Note: Honest self-assessment verification executed in [`../baseline.ipynb`](../baseline.ipynb) (not an externally graded portal quiz score).*

| Check | Expression Tested | Result |
|---|---|---|
| Operator precedence | `(2 + 3 * 4) == 14` | PASS |
| Integer vs. float division | `7 // 2 == 3` and `7 / 2 == 3.5` | PASS |
| Boolean logic | `True and not False` | PASS |
| Identifier data type | `isinstance("00123", str)` | PASS |
| Arithmetic mean | `sum([10, 20, 30]) / 3 == 20.0` | PASS |

**Result:** 5 / 5 self-check assertions passed.

## Day 2 — Environment Verification

Captured from [`environment_check.txt`](environment_check.txt) and [`baseline_output.txt`](baseline_output.txt):
- **Python:** `3.12.16`
- **Platform:** `Linux-6.18.65-x86_64-with-glibc2.39`
- **Git:** `git version 2.56.1` (`/usr/bin/git`)
- **Jupyter:** `/opt/pyenv/versions/3.12.16/bin/jupyter` (`jupyter_core 5.9.1`, `nbconvert 7.18.0`, `ipykernel 7.4.0`)

## Day 3 — Variables, Data Types & I/O

| Variable | Value | Type | Why This Type Matters |
|---|---|---|---|
| `student_name` | `'PRAVEEN M'` | `str` | Text data |
| `student_id` | `'2025UAD1169'` | `str` | Preserves non-numeric ID structure |
| `days_completed` | `5` | `int` | Whole-number count |
| `avg_accuracy` | `0.85` | `float` | Continuous decimal ratio |
| `environment_ready` | `True` | `bool` | Binary status flag |
| `sample_scores` | `[82, 90, 76, 88, 94]` | `list` | Ordered numeric sequence |

## Day 4 — Five Conditional & Loop Exercises (Verified Output)

1. **Even/Odd Check (`ex1_even_or_odd`):** Uses modulo `% 2`.  
   Output: `{0: 'Even', 3: 'Odd', 8: 'Even', 15: 'Odd', 22: 'Even'}`
2. **Reading Categorizer (`ex2_categorize_reading`):** Buckets values into `Low` (<20), `Normal` (20–80), `High` (>80).  
   Output: `{12.5: 'Low', 45.0: 'Normal', 80.0: 'Normal', 93.2: 'High'}`
3. **Count Above Threshold (`ex3_count_above_threshold`):** Loops over `[82, 90, 76, 88, 94, 65, 79]` and counts values `> 80`.  
   Output: **`4` out of `7`** (`82, 90, 88, 94`).
4. **Running Average (`ex4_running_average`):** Tracks cumulative sum with `enumerate(..., start=1)`.  
   Output: `[82.0, 86.0, 82.67, 84.0, 86.0, 82.5, 82.0]`
5. **Vowel Frequency (`ex5_vowel_frequency`):** Case-insensitive dictionary counter over `"Fractal Analytics Data Science"`.  
   Output: `{'a': 6, 'e': 2, 'i': 2, 'o': 0, 'u': 0}`

**Assertions:** All **7 / 7** assertions passed after fixing the expected count in Exercise 3 (`3` → `4`).

## Day 5 — Visual Baseline Artifact

![Fractal Analytics Week 1 Running Average Chart](baseline_metrics.png)

Generated directly inside `baseline.ipynb` from the Day 4 `sample_scores` list. Mean and threshold reference help visualize cumulative smoothing before moving to real CSV datasets in Week 2.
