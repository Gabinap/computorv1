import re

Poly = dict[int, float]

TOKEN = re.compile(r"\s*(\d+(\.?\.\d+)?|[xX]|.)")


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
    if tokens.peek() is not None:
        raise ValueError("Unexpected token(s) remaining.")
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


# expr   := term (('+' | '-') term)*
# term   := factor (['*'] factor)*
# factor := ('+' | '-') power
# power  := atom ['^' atom]
# atom   := NUMBER | 'X' | '(' expr ')'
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
    while tokens.peek() in ("*", "(", "x", "X"):
        if tokens.peek() == "*":
            tokens.next()
        res = poly_mul(res, parse_factor(tokens))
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
        p = parse_atom(tokens)
        p = {i: j for i, j in p.items() if j != 0}
        if any(i != 0 for i in p):
            raise ValueError(
                f"Power can't be a polynomial expression ({p}).")
        b = p.get(0, 0)
        if not b == int(b):
            raise ValueError(f"Power should be an integer ({b}).")
        if b < 0:
            raise ValueError(f"Power can't be negative ({b}).")
        return poly_pow(a, int(b))
    return a


def parse_atom(tokens: Tokens) -> Poly:
    t = tokens.next()
    if t in ("x", "X"):
        return {1: 1}
    elif t == None:
        return
    elif re.fullmatch(r"\d+(\.\d+)?", t):
        return {0: float(t)}
    elif t == "(":
        res = parse_expr(tokens)
        tokens.expect(")")
        return res
    raise ValueError(f"Invalide arg ({t}).")


########## Poly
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
    for _ in range(n):
        res = poly_mul(res, a)
    return res
