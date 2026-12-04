# Q35: Function returning both sum and product of two numbers
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def sum_and_product(a, b):
    return a + b, a * b


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    total, product = sum_and_product(a, b)
    print("Sum =", total)
    print("Product =", product)


if __name__ == "__main__":
    main()
