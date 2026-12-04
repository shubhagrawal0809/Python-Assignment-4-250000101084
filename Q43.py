# Q43: Import math module and calculate square root and factorial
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
    number = read_int("Enter a non-negative integer: ")
    print("Square root =", math.sqrt(number))
    print("Factorial =", math.factorial(number))


if __name__ == "__main__":
    main()
