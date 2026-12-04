# Q30: Demonstrate keyword arguments
def describe(name, age, branch):
    print("Name:", name)
    print("Age:", age)
    print("Branch:", branch)


def main():
    describe(age=20, branch="CSE", name="Divyansh")


if __name__ == "__main__":
    main()
