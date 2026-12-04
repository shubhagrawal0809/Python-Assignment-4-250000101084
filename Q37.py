# Q37: Demonstrate global variables inside a function
counter = 100


def show_global():
    print("Inside function, counter =", counter)


def main():
    print("Outside function, counter =", counter)
    show_global()


if __name__ == "__main__":
    main()
