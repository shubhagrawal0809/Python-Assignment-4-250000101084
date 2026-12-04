# Q13: Function to calculate the area of a circle
import math


def read_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def circle_area(radius):
    return math.pi * radius * radius


def main():
    radius = read_number("Enter radius: ")
    print("Area =", circle_area(radius))


if __name__ == "__main__":
    main()
