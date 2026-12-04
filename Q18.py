# Q18: Function to check whether a number is prime
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def main():
    number = read_int("Enter a number: ")
    if is_prime(number):
        print(number, "is prime.")
    else:
        print(number, "is not prime.")


if __name__ == "__main__":
    main()
