from functools import reduce

def Product(numbers):
    result = reduce(lambda x, y: x * y, numbers)
    print("Product:", result)


def main():
    numbers = [1, 2, 3, 4, 5]
    Product(numbers)


if __name__ == "__main__":
    main()