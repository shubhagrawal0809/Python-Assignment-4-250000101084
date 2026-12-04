# Q28: Function to calculate simple interest with return statement
def read_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


def main():
    principal = read_number("Enter principal: ")
    rate = read_number("Enter rate: ")
    time = read_number("Enter time: ")
    print("Simple Interest =", simple_interest(principal, rate, time))


if __name__ == "__main__":
    main()
