# Q15: Function to check whether a number is even or odd
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def is_even(number):
    return number % 2 == 0


def main():
    number = read_int("Enter a number: ")
    if is_even(number):
        print(number, "is even.")
    else:
        print(number, "is odd.")


if __name__ == "__main__":
    main()
