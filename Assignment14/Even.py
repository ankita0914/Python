CheckEven = lambda No: (No % 2 == 0)

def main():
    No = 10

    print("Input Data:", No)

    Result = CheckEven(No)

    print("Is Even:", Result)


if __name__ == "__main__":
    main()