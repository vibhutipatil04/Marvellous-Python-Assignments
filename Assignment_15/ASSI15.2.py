Even= lambda No : No%2==0

def main():
    Data=[1,2,3,4,5]
    FData= list(filter(Even,Data))
    print("Filter data:",FData)

if __name__=="__main__":
    main()