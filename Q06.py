# Q06: Square root using the math module
import math


def read_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    number = read_number("Enter a number: ")
    print("Square root =", math.sqrt(number))


if __name__ == "__main__":
    main()
