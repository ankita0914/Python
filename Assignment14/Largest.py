Largest = lambda A, B, C: A if A > B and A > C else (B if B > C else C)

def main():
    A = 10
    B = 20
    C = 30

    print("Input Data:", A, B, C)

    Result = Largest(A, B, C)

    print("Largest:", Result)


if __name__ == "__main__":
    main()