"""
Capgemini Sparkathon India — Week 1 Baseline Exercises
BIT Open Hiring Challenges 2025–29 | Domain 2: Software Development & Cloud Technologies

Student Details:
    Name            : PRAVEEN M
    Student ID      : 2025UAD1169
    Register Number : 7376252AD280
    Department      : Artificial Intelligence and Data Science (II Year, PBL)
    College         : Bannari Amman Institute of Technology

Covers Week 1 Optional Daily Guidance (Days 1–5) & Mandatory Deliverable:
    - Day 1: Programming and logic self-assessment checks
    - Day 2: Runtime environment verification helper
    - Day 3: Variables, data types, type conversion, and formatted I/O
    - Day 4: Five conditional and loop exercises
    - Day 5: Reproducible baseline execution summary & timing benchmark
"""

from __future__ import annotations

import platform
import sys
import time
from typing import Any


# ---------------------------------------------------------------------------
# Day 2 — Runtime Environment Check
# ---------------------------------------------------------------------------
def check_environment() -> dict[str, str]:
    """Return basic runtime details for reproducibility logging."""
    return {
        "python_version": sys.version.split()[0],
        "platform": platform.platform(),
        "implementation": platform.python_implementation(),
    }


# ---------------------------------------------------------------------------
# Day 3 — Variables, Data Types & Formatted Input/Output
# ---------------------------------------------------------------------------
def day3_variables_and_io(
    student_name: str = "PRAVEEN M",
    register_no: str = "7376252AD280",
    completed_days: int = 5,
    weekly_target_hours: float = 7.5,
    is_pbl_student: bool = True,
) -> dict[str, Any]:
    """Demonstrate core Python data types, conversions, and formatted output."""
    hours_per_day = weekly_target_hours / completed_days if completed_days else 0.0
    summary = (
        f"Student: {student_name} ({register_no}) | "
        f"Days: {completed_days} | "
        f"Target Hours: {weekly_target_hours:.1f} h ({hours_per_day:.2f} h/day) | "
        f"PBL Track: {is_pbl_student}"
    )
    return {
        "student_name": (student_name, type(student_name).__name__),
        "register_no": (register_no, type(register_no).__name__),
        "completed_days": (completed_days, type(completed_days).__name__),
        "weekly_target_hours": (weekly_target_hours, type(weekly_target_hours).__name__),
        "is_pbl_student": (is_pbl_student, type(is_pbl_student).__name__),
        "hours_per_day": (round(hours_per_day, 2), type(hours_per_day).__name__),
        "summary": summary,
    }


# ---------------------------------------------------------------------------
# Day 4 — Five Conditional and Loop Exercises
# ---------------------------------------------------------------------------
def exercise_1_number_classifier(number: int) -> str:
    """Exercise 1 (Conditionals): Classify an integer as Positive/Negative/Zero and Even/Odd."""
    if number == 0:
        return "Zero (Even)"
    sign = "Positive" if number > 0 else "Negative"
    parity = "Even" if number % 2 == 0 else "Odd"
    return f"{sign} {parity}"


def exercise_2_grade_calculator(score: float) -> str:
    """Exercise 2 (Chained Conditionals): Convert a 0–100 score into a letter grade."""
    if not (0 <= score <= 100):
        raise ValueError(f"Score must be between 0 and 100, got {score}")
    if score >= 90:
        return "O"
    if score >= 80:
        return "A+"
    if score >= 70:
        return "A"
    if score >= 60:
        return "B+"
    if score >= 50:
        return "B"
    return "U (Needs Improvement)"


def exercise_3_fizzbuzz(limit: int) -> list[str]:
    """Exercise 3 (For Loop + Conditionals): Classic FizzBuzz from 1 to limit."""
    if limit < 1:
        raise ValueError(f"Limit must be >= 1, got {limit}")
    output: list[str] = []
    for i in range(1, limit + 1):
        if i % 15 == 0:
            output.append("FizzBuzz")
        elif i % 3 == 0:
            output.append("Fizz")
        elif i % 5 == 0:
            output.append("Buzz")
        else:
            output.append(str(i))
    return output


def exercise_4_is_prime(n: int) -> bool:
    """Exercise 4 (Loop + Square-Root Optimization): Check if integer n is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def exercise_5_fibonacci_sequence(terms: int) -> list[int]:
    """Exercise 5 (Iterative Loop): Generate the first `terms` Fibonacci numbers."""
    if terms < 0:
        raise ValueError(f"Number of terms must be non-negative, got {terms}")
    sequence: list[int] = []
    a, b = 0, 1
    for _ in range(terms):
        sequence.append(a)
        a, b = b, a + b
    return sequence


# ---------------------------------------------------------------------------
# Baseline Performance Check (Simple Timing Measurement)
# ---------------------------------------------------------------------------
def benchmark_primes(upper_bound: int = 10_000) -> tuple[int, float]:
    """Count primes up to upper_bound and measure elapsed wall time in ms."""
    start = time.perf_counter()
    count = sum(1 for num in range(2, upper_bound + 1) if exercise_4_is_prime(num))
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    return count, elapsed_ms


def run_demo() -> None:
    """Execute all Week 1 baseline exercises and print readable results."""
    print("=" * 72)
    print("CAPGEMINI SPARKATHON INDIA — WEEK 1 BASELINE EXECUTION REPORT")
    print("Student: PRAVEEN M | Reg No: 7376252AD280 | Dept: AI & DS (II Year)")
    print("=" * 72)

    print("\n[Day 2] Runtime Environment Verification")
    for key, value in check_environment().items():
        print(f"  - {key:<15}: {value}")

    print("\n[Day 3] Variables, Data Types & Formatted I/O")
    d3 = day3_variables_and_io()
    for key, val in d3.items():
        if key == "summary":
            print(f"  Formatted Output : {val}")
        else:
            print(f"  - {key:<20}: {val[0]!r:<20} (type: {val[1]})")

    print("\n[Day 4] Five Conditional & Loop Exercises")

    sample_nums = [-7, 0, 12, 25]
    print("  1. Number Classifier:")
    for num in sample_nums:
        print(f"     {num:>4} -> {exercise_1_number_classifier(num)}")

    sample_scores = [95, 82, 74, 61, 50, 42]
    print("  2. Grade Calculator:")
    for sc in sample_scores:
        print(f"     {sc:>3} -> Grade {exercise_2_grade_calculator(sc)}")

    print("  3. FizzBuzz (1 to 15):")
    print("     " + ", ".join(exercise_3_fizzbuzz(15)))

    prime_candidates = [1, 2, 17, 21, 97, 100]
    print("  4. Prime Number Checker:")
    for num in prime_candidates:
        print(f"     {num:>3} -> {'Prime' if exercise_4_is_prime(num) else 'Not Prime'}")

    print("  5. Fibonacci Sequence (first 10 terms):")
    print("     " + str(exercise_5_fibonacci_sequence(10)))

    print("\n[Day 5] Baseline Performance Benchmark")
    prime_count, elapsed_ms = benchmark_primes(10_000)
    print(f"  Primes found in [2, 10,000] : {prime_count} (expected: 1229)")
    print(f"  Execution time              : {elapsed_ms:.3f} ms")
    print("=" * 72)
    print("Status: ALL WEEK 1 BASELINE EXERCISES EXECUTED SUCCESSFULLY.")


if __name__ == "__main__":
    run_demo()
