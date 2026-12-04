# Q33: Function that accepts a list and returns its largest element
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


def largest(numbers):
    maximum = numbers[0]
    for value in numbers:
        if value > maximum:
            maximum = value
    return maximum


def main():
    numbers = read_numbers("Enter numbers separated by spaces: ")
    print("Largest =", largest(numbers))


if __name__ == "__main__":
    main()
