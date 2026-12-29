Count = lambda i:i%2==0 

def main():
    Data=[1,2,3,4,5,6]
    FData=list(filter(Count,Data))
    print("Filter Data is:",len(FData))

if __name__=="__main__":
    main()