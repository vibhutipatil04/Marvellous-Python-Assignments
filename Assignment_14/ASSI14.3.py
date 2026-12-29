Max_No= lambda No1,No2: No1 if No1>No2 else No2

def main():
    No1=int(input("Enter first num:"))
    No2=int(input("Enter second num:"))
    print(Max_No(No1,No2))

if __name__=="__main__":
    main()