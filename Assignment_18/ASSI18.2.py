def main():
    N = int(input("Enter number of elements: "))
    Data = []

    for i in range(N):
        num = int(input("Enter the data: "))
        Data.append(num)

    Max = Data[0]  # First element from the list

    for i in Data:
        if i > Max:
            Max = i

    return Max

if __name__ == "__main__":
    print(main())