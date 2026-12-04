# Q12: Function to add two numbers
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def add(a, b):
    return a + b


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print("Sum =", add(a, b))


if __name__ == "__main__":
    main()
