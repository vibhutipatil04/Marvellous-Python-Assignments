def main():
    No = int(input("Enter a number: "))
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if No > 0 and Sum == No:
        print("Perfect number")
    else:
        print("Not a perfect number")

if __name__ == "__main__":
    main()