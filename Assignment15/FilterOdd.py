def Odd(numbers):
    result = list(filter(lambda x: x % 2 != 0, numbers))
    print("Odd Numbers:", result)


def main():
    numbers = [1, 2, 3, 4, 5, 6]
    Odd(numbers)


if __name__ == "__main__":
    main()