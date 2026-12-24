def multiplication_table(n):
    for i in range(1, 11):
        print(n * i, end=" ")


def main():
    num = int(input("Enter a number: "))
    multiplication_table(num)


if __name__ == "__main__":
    main()