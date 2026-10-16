from sys import argv, exit
from .parsing import parse
from .poly import format_reduced, ft_reduce
from .solver import solve


def main():
    if len(argv) > 2:
        print("Usage: python -m srcs <polynomial_equation>")
        exit(1)
    if len(argv) < 2:
        equation = input("Enter a polynomial equation: ")
    else:
        equation = argv[1]
    try:
        coefficients = parse(equation)
        print("Reduced form: "
              + format_reduced(coefficients[0]) + " = "
              + format_reduced(coefficients[1]))
        reduced = ft_reduce(*coefficients)
        print(" "*14 + f"{format_reduced(reduced)} = 0")
        solve(reduced)
    except ValueError as e:
        print("Error:", e)
        exit(1)


if __name__ == "__main__":
    main()