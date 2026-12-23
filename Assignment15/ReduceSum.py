from functools import reduce

def Addition(numbers):
    result = reduce(lambda x, y: x + y, numbers)
    print("Addition:", result)


def main():
    numbers = [10, 20, 30, 40]
    Addition(numbers)


if __name__ == "__main__":
    main()