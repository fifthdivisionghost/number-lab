"""Small number tools built with loops and operators."""


def digits(n):
    """Return the digits of n, left to right."""
    n = abs(n)
    if n == 0:
        return [0]
    result = []
    while n > 0:
        result.append(n % 10)
        n //= 10
    return result[::-1]


def digit_sum(n):
    return sum(digits(n))


def reverse_number(n):
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return rev


def is_palindrome(n):
    return n >= 0 and reverse_number(n) == n


def is_armstrong(n):
    ds = digits(n)
    return n >= 0 and sum(d ** len(ds) for d in ds) == n


def gcd(a, b):
    """Euclid's algorithm."""
    while b != 0:
        a, b = b, a % b
    return abs(a)


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0


def count_one_bits(n):
    """Count the 1 bits of a non-negative number."""
    count = 0
    while n > 0:
        count += n & 1
        n >>= 1
    return count
