# Q21: Function to calculate the sum of digits of a number
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def sum_of_digits(number):
    number = abs(number)
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total


def main():
    number = read_int("Enter a number: ")
    print("Sum of digits =", sum_of_digits(number))


if __name__ == "__main__":
    main()
