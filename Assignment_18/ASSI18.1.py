def main():
    N = int(input("Enter number of element you want it in list: "))
    Data=input("Enter the data:").split(',')
    sum=0
    for i in range(N):
        sum=sum+int(Data[i])
    print(sum)

if __name__ == "__main__":
    main()