from os import environ
from sys import argv, exit, stderr, stdout

from .display import Mode, paint, section, step
from .parsing import parse
from .poly import degree, format_reduced, ft_reduce
from .solver import solve

USAGE = "Usage: python -m srcs [-v | --verbose] [polynomial_equation]"


def parse_args() -> str | None:
    """Read the flags, return the equation if one is given."""
    rest = []
    for arg in argv[1:]:
        if arg in ("-v", "--verbose"):
            Mode.verbose = True
        elif arg in ("-h", "--help"):
            print(USAGE)
            exit(0)
        else:
            rest.append(arg)
    if len(rest) > 1:
        print(USAGE, file=stderr)
        exit(1)
    Mode.color = Mode.verbose and stdout.isatty() and "NO_COLOR" not in environ
    return rest[0] if rest else None


def main():
    equation = parse_args()
    try:
        if equation is None:
            equation = input()
    except EOFError:
        print("Error: no equation provided.", file=stderr)
        exit(1)
    try:
        left, right = parse(equation)
        section("Parsing")
        step("Input:", equation)
        step("Left side:", format_reduced(left))
        step("Right side:", format_reduced(right))
        step("Move everything to the left:",
             f"({format_reduced(left)}) - ({format_reduced(right)}) = 0")
        reduced = ft_reduce(left, right)
        print(paint("Reduced form:", "bold"),
              f"{format_reduced(reduced)} = 0")
        if degree(reduced) > 0:
            print(paint("Polynomial degree:", "bold"), degree(reduced))
        solve(reduced)
    except ValueError as e:
        print(f"Error: {e}", file=stderr)
        exit(1)


if __name__ == "__main__":
    main()
