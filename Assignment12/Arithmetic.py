def Arithmetic(a, b):
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)

    if b != 0:
        print("Division:", a / b)
    else:
        print("Division not possible")


def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    Arithmetic(a, b)


if __name__ == "__main__":
    main()