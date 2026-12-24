def even(num):
    for i in range(2, num + 1, 2):
        print(i, end=" ")


def main():
    num = int(input("Enter a number: "))
    even(num)


if __name__ == "__main__":
    main()