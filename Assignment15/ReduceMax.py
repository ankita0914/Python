from functools import reduce

def Maximum(numbers):
    result = reduce(lambda x, y: x if x > y else y, numbers)
    print("Maximum:", result)


def main():
    numbers = [10, 50, 20, 80, 30]
    Maximum(numbers)


if __name__ == "__main__":
    main()