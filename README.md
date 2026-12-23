_This project has been created as part of the 42 curriculum by gagulhon._
___
# Description
## Introduction

Computor v1 is a 42 maths project, the first of a series meant to get
back in touch with the mathematical tools. It asks for a program that solves a polynomial
equation of degree 2 or lower, and prints:

- the equation in its reduced form,
- its degree,
- its solutions, with the sign of the discriminant when it makes sense.

The only maths allowed are the four basic operations. Square roots,
powers, absolute values and anything else have to be written by hand.

## Project

`computorv1` reads an equation, reduces it to `P(X) = 0`, then solves it
up to the **third degree**. Real and complex solutions are printed as
decimals, with the **irreducible fraction** alongside when there is one.

It goes beyond the mandatory part with six bonus features, on top of the
free form entry:

| Bonus | What it does |
|---|---|
| **Free form entry** | `5 + 4X + X^2 = X^2`: implicit `*`, missing `^1`, terms in any order, on both sides |
| **Input errors** | every syntax or vocabulary mistake ends with a clear message, never a traceback |
| **Expressions** | parentheses and powers of expressions: `(X + 1)^2 = 4X` |
| **Division** | by a constant: `X^2 / 4 = 1`; division by `X` or by `0` is refused |
| **Third degree** | Cardan's method, bisection for three real roots, simple / double / triple roots |
| **Irreducible fractions** | `-1/5 + 2i/5`, `-0.25 (-1/4)` |
| **Intermediate steps** | `-v` prints every step of the computation, in color |

An interactive page, [`docs/degre3.html`](docs/degre3.html), walks through
the third degree on the curve: the bisection step by step, Cardan's
formulas, and where the complex roots hide.
___
# Instructions

## Requirements

- Python 3.10 or newer, nothing else: no dependency, no maths library.

## Usage

```sh
python3 -m srcs "<equation>"        # solve an equation
python3 -m srcs -v "<equation>"     # same, with every intermediate step
python3 -m srcs                     # read the equation from stdin
python3 -m srcs -h                  # usage
```

Colors are only used when the output is a terminal, and can be turned
off with `NO_COLOR=1`. The default output is exactly the subject's.

## Checks

```sh
ruff check srcs
```
___
# Examples

Every block below can be pasted as is in a terminal at the root of the
repository.

## Subject cases

```sh
python3 -m srcs "5 * X^0 + 4 * X^1 - 9.3 * X^2 = 1 * X^0"
python3 -m srcs "5 * X^0 + 4 * X^1 = 4 * X^0"
python3 -m srcs "8 * X^0 - 6 * X^1 + 0 * X^2 - 5.6 * X^3 = 3 * X^0"
python3 -m srcs "6 * X^0 = 6 * X^0"
python3 -m srcs "10 * X^0 = 15 * X^0"
python3 -m srcs "1 * X^0 + 2 * X^1 + 5 * X^2 = 0"
```

```
$ python3 -m srcs "1 * X^0 + 2 * X^1 + 5 * X^2 = 0"
Reduced form: 1 + 2 * X^1 + 5 * X^2 = 0
Polynomial degree: 2
Discriminant is strictly negative, the two complex solutions are:
-1/5 + 2i/5
-1/5 - 2i/5
```

The third one is a degree 3 equation: the subject expects a refusal,
this program solves it (see [Bonus](#bonus)).

## Edge cases

```sh
python3 -m srcs "X^2 - 2X + 1 = 0"        # Δ = 0: one solution
python3 -m srcs "X^2 + 4 = 0"             # purely imaginary: 2i, -2i
python3 -m srcs "0 * X^2 + X = 1"         # null leading term: degree 1
python3 -m srcs "X^2 = X^2"               # everything cancels out
python3 -m srcs "-X^2 = 0"                # negative coefficient
python3 -m srcs "X^2 - 2 = 0"             # irrational: no fraction
python3 -m srcs "X^4 = 1"                 # degree 4: refused
echo "X^2 = 4" | python3 -m srcs          # from stdin
```

| Equation | Result |
|---|---|
| `X^2 - 2X + 1 = 0` | `Discriminant is zero, the solution is: 1` |
| `X^2 + 4 = 0` | `2i`, `-2i` |
| `0 * X^2 + X = 1` | degree 1, `1` |
| `X^2 = X^2` | `Any real number is a solution.` |
| `X^2 - 2 = 0` | `1.414214`, `-1.414214` |
| `X^4 = 1` | `The polynomial degree is strictly greater than 3, I can't solve.` |

## Bonus

**Free form, expressions and division**

```sh
python3 -m srcs "5 + 4 * X + X^2= X^2"    # example of the subject
python3 -m srcs "(X + 1)^2 = 4X"
python3 -m srcs "X^2 / 4 = 1"
python3 -m srcs "6 / 2 / 3 = X"           # left to right: 1
python3 -m srcs "X^(4/2) = 4"             # the exponent is an expression
```

**Third degree**

```sh
python3 -m srcs "X^3 - 6X^2 + 11X - 6 = 0"   # Δ > 0: 1, 2, 3
python3 -m srcs "X^3 = 8"                    # Δ < 0: 2, -1 ± 1.732051i
python3 -m srcs "X^3 - 3X + 2 = 0"           # Δ = 0: -2 (simple), 1 (double)
python3 -m srcs "X^3 = 0"                    # Δ = 0: 0 (triple)
```

**Irreducible fractions**

```sh
python3 -m srcs "3X = 1"                     # 0.333333 (1/3)
python3 -m srcs "9.3X = 1"                   # 0.107527 (10/93)
python3 -m srcs "25X^2 + 50X + 29 = 0"       # -1 ± 2i/5
```

**Intermediate steps**

```sh
python3 -m srcs -v "X^2 + 2X + 5 = 0"
python3 -m srcs -v "X^3 - 6X^2 + 11X - 6 = 0"
```

```
$ python3 -m srcs -v "X^2 + 2X + 5 = 0"
Reduced form: 5 + 2 * X^1 + 1 * X^2 = 0
Polynomial degree: 2
── Degree 2: a·X² + b·X + c = 0
   Coefficients: a = 1, b = 2, c = 5
   Δ = b² - 4ac = 4 - 20 = -16
   Δ < 0, √Δ = i·√(-Δ) = i·4
   Real part -b / 2a = -1
   Imaginary part √(-Δ) / |2a| = 2
Discriminant is strictly negative, the two complex solutions are:
-1 + 2i
-1 - 2i
```

**Input errors**

```sh
python3 -m srcs "X = 1 = 2"       # Equation must contain exactly an '=' sign.
python3 -m srcs "X + Y = 1"       # Invalid arg (Y).
python3 -m srcs "2 * * X = 1"     # Invalid arg (*).
python3 -m srcs "X^2 + = 1"       # Unexpected end of expression.
python3 -m srcs "X^1.5 = 0"       # Power should be an integer (1.5).
python3 -m srcs "X^-1 = 0"        # Power can't be negative (-1).
python3 -m srcs "X / 0 = 1"       # Division by zero.
python3 -m srcs "1 / X = 2"       # Can't divide by a polynomial expression.
python3 -m srcs "1/2X = 1"        # Ambiguous product after '/'.
```
___
# How it works

The program runs in three steps, one module each:

```
"5 + 4X + X^2 = X^2"  →  parsing.py  →  {0: 5, 1: 4}  →  solver.py  →  -1.25 (-5/4)
                                         poly.py: reduce, degree, display
```

A polynomial is a `dict` from power to coefficient: `5 + 4X` is
`{0: 5.0, 1: 4.0}`. Adding, multiplying and raising to a power work on
these dicts, so `(X + 1)^2` is computed like any product.

## Parsing

Each side of the `=` is read by a recursive descent parser, one function
per level of priority:

| Function | Reads | Example |
|---|---|---|
| `parse_expr` | pieces joined by `+` or `-` | `2X^2 - X / 4 + 1` |
| `parse_term` | pieces joined by `*`, `/` or a hidden `*` | `2X^2`, `X / 4` |
| `parse_factor` | an optional sign | `-X^2` |
| `parse_power` | an optional `^` and its exponent | `X^2` |
| `parse_atom` | a number, `X`, or a parenthesis | `4.5`, `(X + 1)` |

The exponent must be an integer, 0 or more: `X^0.5` is `√X` and `X^-1`
is `1/X`, neither of them a polynomial. A division only accepts a
constant, for the same reason.

## Solving

**Degree 1 and 2** use the usual formulas, `-b / a` and
`(-b ± √Δ) / 2a`. When `Δ < 0`, the two solutions are complex
conjugates `-b/2a ± i·√(-Δ)/2a`.

**Degree 3.** The change of variable `X = t - b/3a` removes the `X²`
term and leaves `t³ + pt + q = 0`. The sign of
`Δ = -(4p³ + 27q²)` then picks the method:

| Δ | Roots | Method |
|---|---|---|
| `> 0` | three real | bisection on `[-2m, -m]`, `[-m, m]`, `[m, 2m]`, with `m = √(-p/3)` |
| `< 0` | one real, two complex | Cardan: `u + v` and `-(u+v)/2 ± i·(√3/2)(u - v)` |
| `= 0` | simple + double, or triple | `3q/p` and `-3q/2p`, or `0` |

Cardan's formula would need the cube root of a complex number when
`Δ > 0`. The bisection avoids it: `±m` are the extrema of the curve, so
each of the three intervals holds exactly one root, found in 62 halvings.

## Display

**Fractions.** A solution is shown as a fraction when one with a
denominator up to 1000 matches it. The bound keeps irrational numbers in
decimal form: without it, `√2` would print as `47321/33461`.

**No maths library.** `ft_sqrt` and `ft_cbrt` use Newton's method,
`ft_pow`, `ft_abs`, `ft_round` and `ft_gcd` are written by hand in
`srcs/basics_op.py`.
___
# Resources

- Cubic equation, from the change of variable to Cardan's formula —
  https://en.wikipedia.org/wiki/Cubic_equation
- Desmos, to draw a polynomial and see its roots and extrema —
  https://www.desmos.com/calculator
- Crafting Interpreters, *Parsing Expressions*, the recursive descent
  parser and operator priorities —
  https://craftinginterpreters.com/parsing-expressions.html
___
# How AI was used

AI was used as a support and learning assistant, and for some parts as a
code generator whose output I reviewed and can explain.

- Learning: the maths of the third degree (change of variable,
  discriminant, Cardan, complex roots), explained step by step.
- Debugging and review: explain unexpected behaviors, audit the program
  against the subject by running it.
- Code generation, reviewed: the verbose mode (`srcs/display.py`), making
  some functions easier to read, such as the second and third degree
  solving, and the page `docs/degre3.html`.
- Writing: this README, and the comments in `srcs/parsing.py`.
