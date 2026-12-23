from functools import reduce

def Minimum(numbers):
    result = reduce(lambda x, y: x if x < y else y, numbers)
    print("Minimum:", result)


def main():
    numbers = [10, 50, 20, 80, 30]
    Minimum(numbers)


if __name__ == "__main__":
    main()