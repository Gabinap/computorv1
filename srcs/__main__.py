from sys import argv, exit
from .parsing import parse


def main():
    if len(argv) > 2:
        print("Usage: python -m srcs <polynomial_equation>")
        sys.exit(1)
    if len(argv) < 2:
        equation = input("Enter a polynomial equation: ")
    else:
        equation = argv[1]
    try:
        coefficients = parse(equation)
        print("Parsed coefficients:", coefficients)
    except ValueError as e:
        print("Error:", e)
        exit(1)


if __name__ == "__main__":
    main()