from unittest import TestCase
from function import divide, multiply

class TestFunctions(TestCase):
    def test_divide_result(self):
        dividend = 15
        divisor = 3
        expected_result = 5.0
        self.assertAlmostEqual(divide(dividend,divisor),expected_result, delta=0.0001)

    def test_divide_error_on_zero(self):
        # Approach 1
        # with self.assertRaises(ZeroDivisionError):
        #     divide(5,0)

        # Approach 2
        self.assertRaises(ZeroDivisionError, lambda: divide(3,0))
        # The above approch is useful when we have the function which is not taking the arguments like
        # self.assertRaises(ZeroDivisionError, divide)

    def test_multiply_empty(self):
        with self.assertRaises(ValueError):
            multiply()

    def test_multiply_single_value(self):
        expected = 15
        self.assertEqual(multiply(expected), expected)

    def test_multiply_zero(self):
        expected = 0
        self.assertEqual(multiply(expected), expected)

    def test_multiply_result(self):
        inputs = (3, 5)
        expected = 15
        self.assertEqual(multiply(*inputs), expected)

    def test_multiply_results_with_zero(self):
        inputs = (3, 5, 0)
        expected = 0
        self.assertEqual(multiply(*inputs), expected)

    def test_multiply_negative(self):
        inputs = (3, -5, 2)
        expected = -30
        self.assertEqual(multiply(*inputs), expected)

    def test_multiply_floats(self):
        inputs = (3.0, 2)
        expected = 6.0
        self.assertEqual(multiply(*inputs), expected)
