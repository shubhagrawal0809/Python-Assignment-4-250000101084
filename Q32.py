# Q32: Demonstrate variable-length arguments using *args
def total(*args):
    print("Arguments received:", args)
    return sum(args)


def main():
    print("Sum =", total(10, 20, 30))
    print("Sum =", total(5, 15))


if __name__ == "__main__":
    main()
