# Q47: Generate five random integers using the random module
import random


def main():
    numbers = [random.randint(1, 100) for _ in range(5)]
    print("Five random integers:", numbers)


if __name__ == "__main__":
    main()
