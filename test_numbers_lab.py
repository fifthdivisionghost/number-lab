import unittest

from numbers_lab import *


class NumberTests(unittest.TestCase):
    def test_digits(self):
        self.assertEqual(digits(5937), [5, 9, 3, 7])
        self.assertEqual(digits(0), [0])
        self.assertEqual(digit_sum(5937), 24)

    def test_reverse_and_palindrome(self):
        self.assertEqual(reverse_number(7081), 1807)
        self.assertTrue(is_palindrome(12321))
        self.assertFalse(is_palindrome(10))

    def test_armstrong(self):
        self.assertTrue(is_armstrong(153))
        self.assertFalse(is_armstrong(154))

    def test_gcd_lcm(self):
        self.assertEqual(gcd(60, 24), 12)
        self.assertEqual(lcm(60, 24), 120)

    def test_primes_and_bits(self):
        self.assertFalse(is_prime(91))
        self.assertTrue(is_prime(97))
        self.assertTrue(is_power_of_two(64))
        self.assertFalse(is_power_of_two(0))
        self.assertEqual(count_one_bits(13), 3)


if __name__ == "__main__":
    unittest.main()
