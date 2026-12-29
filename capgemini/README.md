# Domain 2 — Capgemini Sparkathon India (Week 1)

**Challenge:** Sparkathon India (Event #64 / Task Doc Challenge #84)  
**Domain:** Domain 2 — Software Development & Cloud Technologies  
**Student:** PRAVEEN M | **Student ID:** 2025UAD1169 | **Register No:** 7376252AD280  
**Mandatory Week 1 Task:** *Create GitHub repository and record baseline results*

## Files in This Folder

| File | Description |
|---|---|
| [`baseline.py`](baseline.py) | Clean, modular Python implementation covering Days 2–5 (environment check, data types & I/O, 5 conditional/loop exercises, and a prime-counting performance benchmark). |
| [`test_baseline.py`](test_baseline.py) | Automated `unittest` suite verifying normal and edge cases (including `ValueError` validation). |
| [`results/environment_check.txt`](results/environment_check.txt) | Real captured runtime and Git setup verification. |
| [`results/test_output.txt`](results/test_output.txt) | Real captured stdout from running `baseline.py` and `test_baseline.py`. |
| [`results/baseline_results.md`](results/baseline_results.md) | Verified results, logic explanations, and time/space complexity table. |
| [`screenshots/`](screenshots/) | Genuine screenshots of source code, execution/unit-test output, and GitHub repository. |

## How to Run Locally

```bash
cd capgemini
python3 baseline.py
python3 -m unittest test_baseline.py -v
```

## Week 1 Execution Status

- `baseline.py` ran cleanly (Python `3.12.16`, exit code `0`).
- Prime benchmark on `[2, 10,000]` returned **`1229`** primes (matches exact mathematical π(10,000)) in **`3.441 ms`**.
- `test_baseline.py`: **7 / 7 tests passed** in `0.004 s`.

## Week 2 Plan

- Practise arrays, strings, and basic collections.
- Write modular reusable functions and solve beginner problem-solving exercises.
- Practise debugging deliberately broken sample code and submit documented solutions.
