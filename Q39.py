# Q39: Modify a global variable using the global keyword
count = 0


def increment():
    global count
    count += 1
    print("Inside function, count =", count)


def main():
    print("Before, count =", count)
    increment()
    increment()
    print("After, count =", count)


if __name__ == "__main__":
    main()
