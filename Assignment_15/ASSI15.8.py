Div_3_5 = lambda i:i%3==0 and i%5==0

def main():
    Data=[5,15,20,25,30,1,2,3]
    FData=list(filter(Div_3_5,Data))
    print("Filter Data is:",FData)

if __name__=="__main__":
    main()