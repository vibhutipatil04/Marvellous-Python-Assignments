from functools import reduce 

Max_Element = lambda a,b: a if a>b else b

def main():
    Data=[1,2,3,4,5,6]
    RData=reduce(Max_Element,Data)
    print("Reduce Data is:",RData)

if __name__=="__main__":
    main()