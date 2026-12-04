# Q02: Maximum and minimum using built-in functions
def read_numbers(prompt):
    while True:
        raw = input(prompt).replace(",", " ").split()
        try:
            numbers = [float(item) for item in raw]
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue
        if not numbers:
            print("Please enter at least one number.")
            continue
        return numbers


def main():
    numbers = read_numbers("Enter numbers separated by spaces: ")
    print("Maximum =", max(numbers))
    print("Minimum =", min(numbers))


if __name__ == "__main__":
    main()
