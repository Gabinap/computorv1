from .basics_op import ft_abs, ft_gcd, ft_round

Poly = dict[int, float]

EPS = 1e-9


def poly_add(a: Poly, b: Poly) -> Poly:
    res = dict(a)
    for i, cb in b.items():
        res[i] = res.get(i, 0) + cb
    return res


def poly_neg(a: Poly) -> Poly:
    return {i: -c for i, c in a.items()}


def poly_div(a: Poly, b: Poly) -> Poly:
    """Divide a by b, b being a non-zero constant."""
    b = {i: c for i, c in b.items() if ft_abs(c) > EPS}
    if any(i != 0 for i in b):
        raise ValueError("Can't divide by a polynomial expression "
                         f"({format_reduced(b)}).")
    if not b:
        raise ValueError("Division by zero.")
    return {i: c / b[0] for i, c in a.items()}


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
        return f"{c:.6f}".rstrip("0").rstrip(".")
    return str(c)


def to_fraction(x: float) -> tuple[int, int] | None:
    """Return x as (num, den) with den <= 1000, or None if irrational."""
    for den in range(1, 1001):
        num = ft_round(x * den)
        if ft_abs(x - num / den) <= EPS * max(1.0, ft_abs(x)):
            g = ft_gcd(num if num >= 0 else -num, den)
            return num // g, den // g
    return None


def format_fraction(frac: tuple[int, int], is_complex: bool = False) -> str:
    """(-1, 4) -> '-1/4'; complex: (2, 5) -> '2i/5', (1, 1) -> 'i'."""
    num, den = frac
    top = str(num)
    if is_complex:
        top = "i" if num == 1 else f"{num}i"
    return top if den == 1 else f"{top}/{den}"


def format_real(x: float) -> str:
    """-0.25 -> '-0.25 (-1/4)'; integers and irrationals: decimal only."""
    frac = to_fraction(x)
    if frac and frac[1] != 1:
        return f"{format_number(x, True)} ({format_fraction(frac)})"
    return format_number(x, True)


def format_complex(re: float, im: float) -> tuple[str, str]:
    """Return re + im·i and re - im·i, im being never 0."""
    im = ft_abs(im)
    fr, fi = to_fraction(re), to_fraction(im)
    if fr and fi:
        real, imag = format_fraction(fr), format_fraction(fi, True)
    else:
        real, imag = format_number(re, True), format_number(im, True) + "i"
    if ft_abs(re) <= EPS:
        return imag, f"-{imag}"
    return f"{real} + {imag}", f"{real} - {imag}"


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
