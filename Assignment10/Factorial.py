def factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    print("Factorial =", fact)


def main():
    num = int(input("Enter a number: "))
    factorial(num)


if __name__ == "__main__":
    main()