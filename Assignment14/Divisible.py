CheckDivisible = lambda No: (No % 5 == 0)

def main():
    No = 25

    print("Input Data:", No)

    Result = CheckDivisible(No)

    print("Divisible by 5:", Result)


if __name__ == "__main__":
    main()