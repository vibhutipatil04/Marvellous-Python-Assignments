len_Gre_5 = lambda str: len(str)>=5

def main():
    Data=["abcde","Vibhuti","Payal","Janhavi","Sam","Shrav"]
    FData=list(filter(len_Gre_5,Data))
    print("List of strings having length greater than 5:",FData)

if __name__=="__main__":
    main()