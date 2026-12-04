# Q40: Two functions using variables with the same name
def first_function():
    value = "first"
    print("Inside first_function, value =", value)


def second_function():
    value = "second"
    print("Inside second_function, value =", value)


def main():
    first_function()
    second_function()
    print("Local variables of each function are independent.")


if __name__ == "__main__":
    main()
