from MarvellousNum import ChkPrime

def ListPrime():
    N = int(input("Enter number of elements: "))
    Data = []
    Sum = 0

    for i in range(N):
        num = int(input("Enter the data: "))
        Data.append(num)

    for i in Data:
        if ChkPrime(i):
            Sum = Sum + i

    return Sum

if __name__ == "__main__":
    print(ListPrime())