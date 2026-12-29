"""Unit tests for Capgemini Sparkathon India — Week 1 baseline.py."""

import unittest
from baseline import (
    benchmark_primes,
    day3_variables_and_io,
    exercise_1_number_classifier,
    exercise_2_grade_calculator,
    exercise_3_fizzbuzz,
    exercise_4_is_prime,
    exercise_5_fibonacci_sequence,
)


class TestCapgeminiWeek1Baseline(unittest.TestCase):
    def test_day3_types(self):
        result = day3_variables_and_io()
        self.assertEqual(result["student_name"][1], "str")
        self.assertEqual(result["completed_days"][1], "int")
        self.assertEqual(result["weekly_target_hours"][1], "float")
        self.assertEqual(result["is_pbl_student"][1], "bool")
        self.assertEqual(result["hours_per_day"][0], 1.5)

    def test_exercise_1_classifier(self):
        self.assertEqual(exercise_1_number_classifier(-7), "Negative Odd")
        self.assertEqual(exercise_1_number_classifier(-4), "Negative Even")
        self.assertEqual(exercise_1_number_classifier(0), "Zero (Even)")
        self.assertEqual(exercise_1_number_classifier(12), "Positive Even")
        self.assertEqual(exercise_1_number_classifier(25), "Positive Odd")

    def test_exercise_2_grade_calculator(self):
        self.assertEqual(exercise_2_grade_calculator(95), "O")
        self.assertEqual(exercise_2_grade_calculator(80), "A+")
        self.assertEqual(exercise_2_grade_calculator(74), "A")
        self.assertEqual(exercise_2_grade_calculator(65), "B+")
        self.assertEqual(exercise_2_grade_calculator(50), "B")
        self.assertEqual(exercise_2_grade_calculator(35), "U (Needs Improvement)")
        with self.assertRaises(ValueError):
            exercise_2_grade_calculator(105)

    def test_exercise_3_fizzbuzz(self):
        expected = [
            "1", "2", "Fizz", "4", "Buzz",
            "Fizz", "7", "8", "Fizz", "Buzz",
            "11", "Fizz", "13", "14", "FizzBuzz",
        ]
        self.assertEqual(exercise_3_fizzbuzz(15), expected)
        with self.assertRaises(ValueError):
            exercise_3_fizzbuzz(0)

    def test_exercise_4_is_prime(self):
        for p in (2, 3, 5, 7, 11, 17, 97, 997):
            self.assertTrue(exercise_4_is_prime(p), f"Expected {p} to be prime")
        for np_ in (-5, 0, 1, 4, 9, 21, 100):
            self.assertFalse(exercise_4_is_prime(np_), f"Expected {np_} to be non-prime")

    def test_exercise_5_fibonacci(self):
        self.assertEqual(exercise_5_fibonacci_sequence(0), [])
        self.assertEqual(exercise_5_fibonacci_sequence(1), [0])
        self.assertEqual(
            exercise_5_fibonacci_sequence(10),
            [0, 1, 1, 2, 3, 5, 8, 13, 21, 34],
        )
        with self.assertRaises(ValueError):
            exercise_5_fibonacci_sequence(-3)

    def test_benchmark_primes_count(self):
        count, elapsed_ms = benchmark_primes(10_000)
        # Mathematically known pi(10000) = 1229 primes
        self.assertEqual(count, 1229)
        self.assertGreaterEqual(elapsed_ms, 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
