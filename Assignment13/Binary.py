def Binary(num):
    print("Binary:", bin(num)[2:])


def main():
    num = int(input("Enter a number: "))
    Binary(num)


if __name__ == "__main__":
    main()