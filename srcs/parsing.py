import re


def parse(equation: str) -> tuple[dict[int, float], dict[int, float]]:
    """Parse a polynomial equation and return dictionary of coefficients of both."""
    equation = equation.replace(" ", "")
    if equation.count("=") != 1:
        raise ValueError("Equation must contain exactly an '=' sign.")
    left, right = equation.split("=")
    left_terms = parse_side(left)
    right_terms = parse_side(right)
    return (left_terms, right_terms)

FACTOR = r"(?:\d+\.?\d*|\.\d+|[xX](?:\^\d+)?)"
PRODUCT = rf"{FACTOR}(?:\*?{FACTOR})*"
SIDE_PATTERN = re.compile(rf"[+-]?{PRODUCT}(?:[+-]{PRODUCT})*")
TERM_PATTERN = re.compile(rf"([+-]?)({PRODUCT})")


def parse_side(side: str) -> dict[int, float]:
    """Call parse_eq to parse each time a bracket is found."""
    while "(" in side:
        side = re.sub(r"\(([^()]+)\)", lambda m: f"({parse_eq(m.group(1))})", side)
    return parse_eq(side)


def parse_eq(side: str) -> dict[int, float]:
    """Parse one side of the equation and return {degree: coefficient}.

    A term is a product of factors (a number or X[^n]) joined by '*',
    e.g. "4*X^0*5" or "X*X*2".
    """
    if not SIDE_PATTERN.fullmatch(side):
        raise ValueError(f"Invalid syntax: '{side}'")
    coefficients: dict[int, float] = {}
    for sign, product in TERM_PATTERN.findall(side):
        coeff = -1.0 if sign == "-" else 1.0
        degree = 0
        for factor in product.split("*"):
            if factor[0] in "xX":
                degree += int(factor[2:]) if "^" == factor[1] else 1
            else:
                coeff *= float(factor)
        coefficients[degree] = coefficients.get(degree, 0) + coeff
    return coefficients
