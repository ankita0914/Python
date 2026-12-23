Maximum = lambda A, B: A if A > B else B

def main():
    A = 10
    B = 20

    print("Input Data:", A, B)

    Result = Maximum(A, B)

    print("Maximum:", Result)


if __name__ == "__main__":
    main()