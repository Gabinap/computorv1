def ft_sqrt(n: float) -> float:
    """Return the square root of a number (Newton's method)."""
    if n != n:  # noqa: PLR0124
        raise ValueError(f"{n} is not a number.")
    if n == n*2 and n != 0:
        raise ValueError("An infinit number don't have a square root ({n}).")
    if n < 0.0:
        raise ValueError(
            f"Cannot compute square root of a negative number ({n}).")
    if n == 0.0:
        return 0.0
    x = nx = n
    for _ in range(1000):
        nx = (x + n / x) / 2
        if ft_abs(nx - x) <= 1e-15 * nx:
            break
        x = nx
    return nx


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


def ft_round(x: float) -> int:
    """Return the nearest integer, halves away from zero."""
    return int(x + 0.5) if x >= 0 else -int(-x + 0.5)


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


def ft_cbrt(n: float) -> float:
    if n != n:  # noqa: PLR0124
        raise ValueError(f"{n} is not a number.")
    if n == n*2 and n != 0:
        raise ValueError("An infinit number don't have a cubic root ({n}).")
    signe = 1
    if n < 0.0:
        n *= -1
        signe = -1
    if n == 0.0:
        return 0.0

    facteur = 1
    while n >= 8:
        n /= 8
        facteur *= 2
    while n < 1:
        n *= 8
        facteur /= 2
    x = n
    while True:
        nx = (2*x + n / ft_pow(x, 2)) / 3
        if nx >= x:
            break
        x = nx

    return nx * signe * facteur
