def ft_sqrt(n: float) -> float:
    """Return the square root of a number (Newton's method)."""
    if n < 0.0:
        raise ValueError(
            f"Cannot compute square root of a negative number ({n}).")
    if n == 0.0:
        return 0.0
    x = n
    for _ in range(100):
        x = (x + n / x) / 2
    return x


def ft_abs(x: float) -> float:
    """Return the absolute value of a number."""
    return x if x >= 0 else -x


def ft_pow(x: float, n: int) -> float:
    """Return the power of a number."""
    if n < 0:
        return 1 / ft_pow(x, -n)
    result = 1.0
    for _ in range(n):
        result *= x
    return result


def ft_gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of two numbers."""
    if a < 0:
        raise ValueError(f"Cannot compute GCD of a negative number ({a}).")
    if b < 0:
        raise ValueError(f"Cannot compute GCD of a negative number ({b}).")
    while b:
        a, b = b, a % b
    return a


def ft_mod(a: int, b: int) -> int:
    """Return the modulus of two numbers."""
    if b == 0:
        raise ValueError("Cannot compute modulus with a divisor of zero.")
    return a - b * (a // b)