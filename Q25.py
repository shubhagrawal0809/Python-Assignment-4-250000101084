# Q25: Function to find the length of a string without len()
def string_length(text):
    count = 0
    for _ in text:
        count += 1
    return count


def main():
    text = input("Enter a string: ")
    print("Length =", string_length(text))


if __name__ == "__main__":
    main()
