# Q08: GCD and LCM using mathematical functions
import math


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    a = read_int("Enter first number: ")
    b = read_int("Enter second number: ")
    if a == 0 or b == 0:
        print("GCD and LCM require non-zero positive integers.")
        return
    gcd = math.gcd(a, b)
    lcm = abs(a * b) // gcd
    print("GCD =", gcd)
    print("LCM =", lcm)


if __name__ == "__main__":
    main()
