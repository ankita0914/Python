def StringLength(names):
    result = list(filter(lambda x: len(x) > 5, names))
    print("Strings:", result)


def main():
    names = ["Python", "Java", "Automation", "C", "Machine"]
    StringLength(names)


if __name__ == "__main__":
    main()