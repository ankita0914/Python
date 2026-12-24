def ChkGreater(A, B):
    if A > B:
        print(A, "is greater")
    else:
        print(B, "is greater")


def main():
    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    ChkGreater(A, B)


if __name__ == "__main__":
    main()