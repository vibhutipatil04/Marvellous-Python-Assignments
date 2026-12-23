def main():
    No=int(input("Enter any number:"))
    if No%3==0 and No%5==0:
        print("Number is divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5")

if __name__=="__main__":
    main()