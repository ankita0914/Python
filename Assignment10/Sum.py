def sum_natural(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total


def main():
    num = int(input("Enter a number: "))
    result = sum_natural(num)
    print(result)


if __name__ == "__main__":
    main()