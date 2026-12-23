def SumDigits(num):
    total = 0
    num = abs(num)

    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10

    print("Sum of digits:", total)


def main():
    num = int(input("Enter a number: "))
    SumDigits(num)


if __name__ == "__main__":
    main()