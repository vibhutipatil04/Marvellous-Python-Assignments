def main():
    No = input("Enter a number: ")
    Reverse = No[::-1]

    if No == Reverse:
        print("Palindrome number")
    else:
        print("Not a palindrome number")

if __name__ == "__main__":
    main()