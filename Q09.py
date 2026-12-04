# Q09: Sine, cosine and tangent for a given angle
import math


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    angle = read_number("Enter angle in degrees: ")
    radians = math.radians(angle)
    print("sin =", math.sin(radians))
    print("cos =", math.cos(radians))
    print("tan =", math.tan(radians))


if __name__ == "__main__":
    main()
