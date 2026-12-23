def Divisible(numbers):
    result = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, numbers))
    print("Divisible by 3 and 5:", result)


def main():
    numbers = [10, 15, 20, 30, 45, 50, 60]
    Divisible(numbers)


if __name__ == "__main__":
    main()