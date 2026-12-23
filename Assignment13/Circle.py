def Area(r):
    area = 3.14 * r * r
    print("Area of Circle:", area)


def main():
    r = float(input("Enter radius: "))
    Area(r)


if __name__ == "__main__":
    main()