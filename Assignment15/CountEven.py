def Count(numbers):
    result = len(list(filter(lambda x: x % 2 == 0, numbers)))
    print("Count of Even Numbers:", result)


def main():
    numbers = [1, 2, 3, 4, 5, 6, 8]
    Count(numbers)


if __name__ == "__main__":
    main()