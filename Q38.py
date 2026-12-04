# Q38: Difference between local and global variables with the same name
value = 10


def show_values():
    value = 20
    print("Local value =", value)


def main():
    print("Global value =", value)
    show_values()
    print("Global value after function call =", value)


if __name__ == "__main__":
    main()
