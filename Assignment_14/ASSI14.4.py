Mini_No= lambda No1,No2 : No1 if No1<No2 else No2

def main():
    No1=int(input("Enter the first number:"))
    No2=int(input("Enter the second number:"))

    print(Mini_No(No1,No2))

if __name__=="__main__":
    main()