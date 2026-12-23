def ReverseNumber(num):
    rev = 0
    num = abs(num)

    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10

    print("Reverse:", rev)


def main():
    num = int(input("Enter a number: "))
    ReverseNumber(num)


if __name__ == "__main__":
    main()