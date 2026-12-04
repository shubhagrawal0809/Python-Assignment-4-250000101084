# Q27: Function that returns the greatest of three numbers
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def greatest(a, b, c):
    return max(a, b, c)


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    c = read_number("Enter third number: ")
    print("Greatest =", greatest(a, b, c))


if __name__ == "__main__":
    main()
