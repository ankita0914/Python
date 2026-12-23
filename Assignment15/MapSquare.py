def Square(numbers):
    result = list(map(lambda x: x * x, numbers))
    print("Squares:", result)


def main():
    numbers = [1, 2, 3, 4, 5]
    Square(numbers)


if __name__ == "__main__":
    main()