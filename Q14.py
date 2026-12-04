# Q14: Function to find the square and cube of a number
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def square_and_cube(number):
    return number * number, number * number * number


def main():
    number = read_number("Enter a number: ")
    square, cube = square_and_cube(number)
    print("Square =", square)
    print("Cube =", cube)


if __name__ == "__main__":
    main()
