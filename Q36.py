# Q36: Demonstrate local variables inside a function
def show_local():
    local_value = 42
    print("Inside function, local_value =", local_value)


def main():
    show_local()
    print("Local variables are not accessible outside the function.")


if __name__ == "__main__":
    main()
