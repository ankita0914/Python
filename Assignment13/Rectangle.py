def Area(l, w):
    area = l * w
    print("Area of Rectangle:", area)


def main():
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    Area(l, w)


if __name__ == "__main__":
    main()