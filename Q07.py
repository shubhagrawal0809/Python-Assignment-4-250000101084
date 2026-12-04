# Q07: Factorial using the math module
import math


def read_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Please enter a non-negative integer.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter a number: ")
    print("Factorial =", math.factorial(number))


if __name__ == "__main__":
    main()
