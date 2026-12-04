# Q10: Demonstrate ceil(), floor() and sqrt()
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
    print("ceil =", math.ceil(number))
    print("floor =", math.floor(number))
    print("sqrt =", math.sqrt(number))


if __name__ == "__main__":
    main()
