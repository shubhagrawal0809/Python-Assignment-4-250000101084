# Q20: Function to reverse a given string
def reverse_string(text):
    result = ""
    for char in text:
        result = char + result
    return result


def main():
    text = input("Enter a string: ")
    print("Reversed:", reverse_string(text))


if __name__ == "__main__":
    main()
