from functools import reduce

Add=lambda a,b:a+b 

def main():
    Data=[1,2,3,4,5,6]
    RData=reduce(Add,Data)
    print("Reduce Data is:",RData)

if __name__=="__main__":
    main()