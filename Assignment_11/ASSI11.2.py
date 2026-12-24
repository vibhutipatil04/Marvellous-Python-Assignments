#Write a program which accept one number and print count of digits in that number.
def main():
    No = int(input("Enter a number: "))
    No = abs(No)
    Count = 0

    if No == 0:
        Count = 1

    while No > 0:
        Count = Count + 1
        No = No // 10

    print("Count of digits:", Count)

if __name__ == "__main__":
    main()
