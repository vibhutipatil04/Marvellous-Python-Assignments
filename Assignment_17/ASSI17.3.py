def main():
    No=int(input("Enter first number= "))
    fact=1
    for i in range(1,No+1):
        fact=fact*i
        print(fact)

if __name__=="__main__":
    main()