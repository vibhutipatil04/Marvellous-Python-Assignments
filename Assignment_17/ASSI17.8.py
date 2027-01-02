def main():
    No = int(input("Enter a number: "))

    for i in range(1,No+1):
        for j in range(i):
            print(j+1, end=" ")
        print()

if __name__ == "__main__":
    main()