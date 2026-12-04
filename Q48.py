# Q48: Use the math module to evaluate a mathematical expression
import math


def main():
    a = 3
    b = 4
    result = math.sqrt(a ** 2 + b ** 2)
    print("Hypotenuse of sides {} and {} = {}".format(a, b, result))
    print("sin(pi/2) =", math.sin(math.pi / 2))


if __name__ == "__main__":
    main()
