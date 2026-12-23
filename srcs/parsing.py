import re

from .poly import (
    Poly,
    format_reduced,
    poly_add,
    poly_div,
    poly_mul,
    poly_neg,
    poly_pow,
)

TOKEN = re.compile(r"\s*(\d+(?:\.\d+)?|[xX]|\S)")


def parse(equation: str) -> tuple[Poly, Poly]:
    """Split on '=' and return (left, right) polynomials."""
    if equation.count("=") != 1:
        raise ValueError("Equation must contain exactly an '=' sign.")
    left, right = equation.split("=")
    return parse_side(left), parse_side(right)


def parse_side(text: str) -> Poly:
    """Tokenize `text`, call parse_expr, fail if tokens remain."""
    tokens = Tokens(text)
    result = parse_expr(tokens)
    t = tokens.peek()
    if t is not None:
        raise ValueError(f"Unexpected token(s) remaining: {t}.")
    return result


class Tokens:
    def __init__(self, text: str):
        self.tokens = TOKEN.findall(text)
        self.pos = 0

    def peek(self) -> str | None:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def next(self) -> str | None:
        if self.pos < len(self.tokens):
            tok = self.tokens[self.pos]
            self.pos += 1
            return tok
        return None

    def expect(self, tok: str) -> None:
        if self.peek() != tok:
            raise ValueError(f"Expected token '{tok}', got '{self.peek()}'.")
        self.next()


# How one side of the equation is read.
# Each function handles one level of priority and calls the next one
# to read the pieces it combines. Example: "2X^2 - X / 4 + 1".
#
# parse_expr    pieces joined by '+' or '-'
#               "2X^2 - X / 4 + 1"  ->  "2X^2", "X / 4", "1"
#
# parse_term    pieces joined by '*', '/', or nothing (hidden '*')
#               "2X^2"   ->  "2", "X^2"
#               "X / 4"  ->  "X", "4"
#
# parse_factor  a piece with an optional '+' or '-' in front
#               "-X^2"   ->  minus "X^2"
#
# parse_power   a piece with an optional '^' and exponent
#               "X^2"    ->  "X", exponent "2" (integer, 0 or more)
#
# parse_atom    the smallest piece: a number, X, or a parenthesis
#               "4", "4.5", "X", "(X + 1)"
#
# A hidden '*' right after '/' is refused: "1/2X" could mean
# (1/2) * X or 1 / (2X).
def parse_expr(tokens: Tokens) -> Poly:
    res = parse_term(tokens)
    while tokens.peek() in ("+", "-"):
        op = tokens.next()
        term = parse_term(tokens)
        if op == "-":
            term = poly_neg(term)
        res = poly_add(res, term)
    return res


def parse_term(tokens: Tokens) -> Poly:
    res = parse_factor(tokens)
    op = None
    while tokens.peek() in ("*", "/", "(", "x", "X"):
        prev, op = op, tokens.peek()
        if op in ("*", "/"):
            tokens.next()
        elif prev == "/":
            raise ValueError("Ambiguous product after '/': "
                             "write (a / b) * X or a / (b * X).")
        factor = parse_factor(tokens)
        res = poly_div(res, factor) if op == "/" else poly_mul(res, factor)
    return res


def parse_factor(tokens: Tokens) -> Poly:
    sign = tokens.peek()
    if sign in ("-", "+"):
        tokens.next()
    res = parse_power(tokens)
    if sign == "-":
        res = poly_neg(res)
    return res


def parse_power(tokens: Tokens) -> Poly:
    a = parse_atom(tokens)
    if tokens.peek() == "^":
        tokens.next()
        p = parse_factor(tokens)
        p = {i: j for i, j in p.items() if j != 0}
        if any(i != 0 for i in p):
            raise ValueError("Power can't be a polynomial "
                             f"expression ({format_reduced(p)}).")
        b = p.get(0, 0)
        if not b == int(b):
            raise ValueError(f"Power should be an integer ({b}).")
        if b < 0:
            raise ValueError(f"Power can't be negative ({int(b)}).")
        return poly_pow(a, int(b))
    return a


def parse_atom(tokens: Tokens) -> Poly:
    t = tokens.next()
    if t in ("x", "X"):
        return {1: 1.0}
    elif not t:
        raise ValueError("Unexpected end of expression.")
    elif re.fullmatch(r"\d+(\.\d+)?", t):
        return {0: float(t)}
    elif t == "(":
        res = parse_expr(tokens)
        tokens.expect(")")
        return res
    raise ValueError(f"Invalid arg ({t}).")

