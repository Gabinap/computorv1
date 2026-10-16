from .basics_op import ft_abs

Poly = dict[int, float]

EPS = 1e-9


def poly_add(a: Poly, b: Poly) -> Poly:
    res = dict(a)
    for i, cb in b.items():
        res[i] = res.get(i, 0) + cb
    return res


def poly_neg(a: Poly) -> Poly:
    return {i: -c for i, c in a.items()}


def poly_mul(a: Poly, b: Poly) -> Poly:
    res: Poly = {}
    for i, ca in a.items():
        for j, cb in b.items():
            res[i + j] = res.get(i + j, 0) + ca * cb
    return res


def poly_pow(a: Poly, n: int) -> Poly:
    res: Poly = {0: 1.0}
    if n > 1000:
        raise ValueError("Power can't be superior to 1000 "
                         f"due to optimisation ({n})")
    for _ in range(n):
        res = poly_mul(res, a)
    return res


def ft_reduce(left: Poly, right: Poly) -> Poly:
    return poly_add(left, poly_neg(right))


def degree(poly: Poly) -> int:
    return max((i for i, c in poly.items() if ft_abs(c) > EPS), default=0)


def format_number(c: float, format: bool = False) -> str:
    """5.0 -> '5', 9.3 -> '9.3'."""
    if ft_abs(c - int(c)) <= 1e-6:
        return str(int(c))
    elif format:
        return f"{c:.6f}"
    return str(c)


def format_reduced(poly: Poly) -> str:
    """Compact form: null terms are skipped, '0' if nothing is left."""
    string = []
    for k in range(degree(poly) + 1):
        c = poly.get(k, 0)
        if ft_abs(c) <= EPS:
            continue
        if string:
            string.append("-" if c < 0 else "+")
            c = ft_abs(c)
        number = format_number(c)
        string.append(number if k == 0 else f"{number} * X^{k}")
    return " ".join(string) if string else "0"
