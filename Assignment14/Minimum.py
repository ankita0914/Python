Minimum = lambda A, B: A if A < B else B

def main():
    A = 10
    B = 20

    print("Input Data:", A, B)

    Result = Minimum(A, B)

    print("Minimum:", Result)


if __name__ == "__main__":
    main()