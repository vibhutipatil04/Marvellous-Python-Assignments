from functools import reduce 

Mini_Element = lambda a,b: b if a>b else a

def main():
    Data=[1,2,3,4,5,6]
    RData=reduce(Mini_Element,Data)
    print("Reduce Data is:",RData)

if __name__=="__main__":
    main()