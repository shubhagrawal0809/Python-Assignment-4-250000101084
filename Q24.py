# Q24: Function to count vowels in a given string
def count_vowels(text):
    return sum(1 for char in text.lower() if char in "aeiou")


def main():
    text = input("Enter a string: ")
    print("Number of vowels =", count_vowels(text))


if __name__ == "__main__":
    main()
