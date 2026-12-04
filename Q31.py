# Q31: Demonstrate default arguments
def greet(name, message="Hello"):
    print(message + ",", name)


def main():
    greet("Divyansh")
    greet("Divyansh", message="Welcome")


if __name__ == "__main__":
    main()
