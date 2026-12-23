CheckOdd = lambda No: (No % 2 != 0)

def main():
    No = 5

    print("Input Data:", No)

    Result = CheckOdd(No)

    print("Is Odd:", Result)


if __name__ == "__main__":
    main()