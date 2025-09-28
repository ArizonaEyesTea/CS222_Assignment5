import unittest
from Assignment5 import fahrenheit_to_celsius, fibonacci

class TestAssignment5(unittest.TestCase):

    def test_f_to_c_conversion_known_points(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(32), 0.0, places=3)
        self.assertAlmostEqual(fahrenheit_to_celsius(212), 100.0, places=3)
        self.assertAlmostEqual(fahrenheit_to_celsius(68.0), 20.0, places=3)

    def test_f_to_c_type_error_handling(self):
        with self.assertRaisesRegex(TypeError, "Input must be a numeric value"):
            fahrenheit_to_celsius("70")
        with self.assertRaisesRegex(TypeError, "Input must be a numeric value"):
            fahrenheit_to_celsius([70])

    def test_fibonacci_base_and_small_values(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(6), 8)

    def test_fibonacci_value_error_handling(self):
        with self.assertRaisesRegex(ValueError, "Input 'n' must be a non-negative integer"):
            fibonacci(-1)
        with self.assertRaisesRegex(ValueError, "Input 'n' must be a non-negative integer"):
            fibonacci(-10)

    def test_fibonacci_type_error_handling(self):
        with self.assertRaisesRegex(TypeError, "Input 'n' must be an integer"):
            fibonacci(5.5)
        with self.assertRaisesRegex(TypeError, "Input 'n' must be an integer"):
            fibonacci("5")


if __name__ == '__main__':
    unittest.main()
