#PRIME NUMBER OR NOT
def main():
    No = int(input("Enter a number: "))
    Count = 0

    for i in range(1, No + 1):
        if No % i == 0:
            Count = Count + 1

    if Count == 2:
        print("Prime number")
    else:
        print("Not a prime number")

if __name__ == "__main__":
    main()