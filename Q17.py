# Q17: Function to calculate the factorial of a number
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


def factorial(number):
    result = 1
    for i in range(1, number + 1):
        result *= i
    return result


def main():
    number = read_int("Enter a number: ")
    print("Factorial =", factorial(number))


if __name__ == "__main__":
    main()
