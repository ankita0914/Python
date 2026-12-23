def CountDigits(num):
    count = 0
    num = abs(num)

    while num > 0:
        count = count + 1
        num = num // 10

    print("Count of digits:", count)


def main():
    num = int(input("Enter a number: "))
    CountDigits(num)


if __name__ == "__main__":
    main()