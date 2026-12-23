def Even(numbers):
    result = list(filter(lambda x: x % 2 == 0, numbers))
    print("Even Numbers:", result)


def main():
    numbers = [1, 2, 3, 4, 5, 6]
    Even(numbers)


if __name__ == "__main__":
    main()