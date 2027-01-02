def main():
    N = int(input("Enter number of elements: "))
    Data = []

    for i in range(N):
        num = int(input("Enter the data: "))
        Data.append(num)

    Min = Data[0]

    for i in Data:
        if i < Min:
            Min = i

    return Min

if __name__ == "__main__":
    print(main())