# Q34: Function returning uppercase and lowercase character counts
def count_case(text):
    upper = sum(1 for char in text if char.isupper())
    lower = sum(1 for char in text if char.islower())
    return upper, lower


def main():
    text = input("Enter a string: ")
    upper, lower = count_case(text)
    print("Uppercase =", upper)
    print("Lowercase =", lower)


if __name__ == "__main__":
    main()
