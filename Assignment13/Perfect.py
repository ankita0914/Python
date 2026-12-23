def Perfect(num):
    total = 0

    for i in range(1, num):
        if num % i == 0:
            total = total + i

    if total == num and num > 0:
        print("Perfect Number")
    else:
        print("Not Perfect Number")


def main():
    num = int(input("Enter a number: "))
    Perfect(num)


if __name__ == "__main__":
    main()