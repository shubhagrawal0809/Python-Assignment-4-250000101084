# Q01: Demonstrate abs(), round() and pow()
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    number = read_number("Enter a number: ")
    print("abs =", abs(number))
    print("round =", round(number))
    print("pow (squared) =", pow(number, 2))


if __name__ == "__main__":
    main()
