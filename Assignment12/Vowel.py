def CheckVowel(ch):
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")


def main():
    ch = input("Enter a character: ")
    CheckVowel(ch)


if __name__ == "__main__":
    main()