def main():
    ch=input("Enter any character:")
    if ch in "AEIOUaeiou":
        print("Character is vowel")
    else:
        print("Character is consonant")

if __name__=="__main__":
    main()