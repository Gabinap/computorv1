from sys import argv, exit, stderr

from .parsing import parse
from .poly import degree, format_reduced, ft_reduce
from .solver import solve


def main():
    if len(argv) > 2:
        print("Usage: python -m srcs [polynomial_equation]", file=stderr)
        exit(1)
    try:
        equation = argv[1] if len(argv) == 2 else input()
    except EOFError:
        print("Error: no equation provided.", file=stderr)
        exit(1)
    try:
        reduced = ft_reduce(*parse(equation))
        print(f"Reduced form: {format_reduced(reduced)} = 0")
        if degree(reduced) > 0:
            print(f"Polynomial degree: {degree(reduced)}")
        solve(reduced)
    except ValueError as e:
        print(f"Error: {e}", file=stderr)
        exit(1)


if __name__ == "__main__":
    main()
