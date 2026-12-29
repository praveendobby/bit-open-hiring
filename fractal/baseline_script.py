"""
Fractal Analytics — Week 1 Baseline Exercises
BIT Open Hiring Challenges 2025–29 | Domain 1: AI & Data Intelligence

Student Details:
    Name            : PRAVEEN M
    Student ID      : 2025UAD1169
    Register Number : 7376252AD280
    Department      : Artificial Intelligence and Data Science (II Year, PBL)
    College         : Bannari Amman Institute of Technology

Covers Week 1 Optional Daily Guidance (Days 1–5) & Mandatory Deliverable:
    - Day 1: Python, logic & data literacy baseline checks
    - Day 2: Python, Jupyter & Git environment verification
    - Day 3: Variables, data types, type conversion & formatted I/O
    - Day 4: Five conditional and loop exercises
    - Day 5: Record verified baseline results in GitHub repository
"""

from __future__ import annotations

import platform
import shutil
import subprocess
import sys


def verify_environment() -> dict[str, str]:
    """Check Python, Jupyter, and Git availability."""
    info = {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "git": shutil.which("git") or "not found",
        "jupyter": shutil.which("jupyter") or "not found",
    }
    if info["git"] != "not found":
        info["git_version"] = subprocess.check_output(
            ["git", "--version"], text=True
        ).strip()
    if info["jupyter"] != "not found":
        info["jupyter_version"] = subprocess.check_output(
            ["jupyter", "--version"], text=True
        ).splitlines()[0].strip()
    return info


# --- Day 3: Variables, Data Types & I/O ---
def data_types_overview() -> list[tuple[str, object, str]]:
    """Return representative variables across Python core types used in analytics."""
    student_name = "PRAVEEN M"          # str: categorical / text value
    student_id = "2025UAD1169"          # str: unique identifier (keep as text)
    days_completed = 5                  # int: discrete count
    avg_accuracy = 0.85                 # float: continuous metric (e.g., ratio)
    environment_ready = True            # bool: binary flag
    sample_scores = [82, 90, 76, 88, 94]  # list: ordered mutable collection

    return [
        ("student_name", student_name, type(student_name).__name__),
        ("student_id", student_id, type(student_id).__name__),
        ("days_completed", days_completed, type(days_completed).__name__),
        ("avg_accuracy", avg_accuracy, type(avg_accuracy).__name__),
        ("environment_ready", environment_ready, type(environment_ready).__name__),
        ("sample_scores", sample_scores, type(sample_scores).__name__),
    ]


# --- Day 4: Five Conditional & Loop Exercises ---
def ex1_even_or_odd(n: int) -> str:
    """Exercise 1: Check whether an integer is Even or Odd."""
    return "Even" if n % 2 == 0 else "Odd"


def ex2_categorize_reading(value: float, low: float = 20.0, high: float = 80.0) -> str:
    """Exercise 2: Bucket a numeric reading into Low, Normal, or High (data literacy)."""
    if value < low:
        return "Low"
    if value <= high:
        return "Normal"
    return "High"


def ex3_count_above_threshold(values: list[float], threshold: float) -> int:
    """Exercise 3: Count records strictly above a given threshold using a for loop."""
    count = 0
    for v in values:
        if v > threshold:
            count += 1
    return count


def ex4_running_average(values: list[float]) -> list[float]:
    """Exercise 4: Compute cumulative (running) mean across a sequence."""
    running_means: list[float] = []
    total = 0.0
    for idx, val in enumerate(values, start=1):
        total += val
        running_means.append(round(total / idx, 2))
    return running_means


def ex5_vowel_frequency(text: str) -> dict[str, int]:
    """Exercise 5: Count frequency of each vowel (case-insensitive) in a string."""
    vowels = "aeiou"
    freq = {v: 0 for v in vowels}
    for ch in text.lower():
        if ch in freq:
            freq[ch] += 1
    return freq


def main() -> None:
    print("=" * 72)
    print("FRACTAL ANALYTICS — WEEK 1 BASELINE EXECUTION SUMMARY")
    print("Student: PRAVEEN M | Reg No: 7376252AD280 | Dept: AI & DS (II Year)")
    print("=" * 72)

    print("\n[Day 2] Environment Verification")
    for k, v in verify_environment().items():
        print(f"  - {k:<16}: {v}")

    print("\n[Day 3] Variables, Data Types & I/O")
    for name, val, dtype in data_types_overview():
        print(f"  - {name:<20}: {val!r:<28} ({dtype})")

    print("\n[Day 4] Five Conditional & Loop Exercises")
    nums = [3, 8, 15, 22, 0]
    print("  1. Even/Odd Check       :", {n: ex1_even_or_odd(n) for n in nums})

    readings = [12.5, 45.0, 80.0, 93.2]
    print("  2. Reading Categories   :", {r: ex2_categorize_reading(r) for r in readings})

    scores = [82, 90, 76, 88, 94, 65, 79]
    print(f"  3. Scores > 80          : {ex3_count_above_threshold(scores, 80)} out of {len(scores)}")

    print("  4. Running Average      :", ex4_running_average(scores))

    sample_text = "Fractal Analytics Data Science"
    print(f"  5. Vowel Frequency      : '{sample_text}' -> {ex5_vowel_frequency(sample_text)}")

    print("\n[Self-Check Verification Assertions]")
    assert ex1_even_or_odd(8) == "Even" and ex1_even_or_odd(15) == "Odd"
    assert ex2_categorize_reading(15) == "Low"
    assert ex2_categorize_reading(50) == "Normal"
    assert ex2_categorize_reading(95) == "High"
    assert ex3_count_above_threshold(scores, 80) == 4
    assert ex4_running_average([10, 20, 30]) == [10.0, 15.0, 20.0]
    assert sum(ex5_vowel_frequency("aeiou").values()) == 5
    print("  All 7 baseline assertions PASSED.")
    print("=" * 72)


if __name__ == "__main__":
    main()
