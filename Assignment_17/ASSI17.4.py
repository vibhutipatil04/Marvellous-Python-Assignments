#Write a program which accept one number from user and return addition of its factor.

def main():
    No=int(input("Enter first number= "))
    sum=0
    for i in range(1,No):
        if(No%i==0):
            sum=sum+i
    print(sum)

if __name__=="__main__":
    main()