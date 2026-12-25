def CountDigit(no):
    iCount = 0

    if no == 0:
        iCount = 1
    else:
        while no > 0:
            no = no//10
            iCount+=1
    
    return iCount      

def main():
    iRet = 0

    No = int(input("Enter number : "))

    iRet = CountDigit(No)
    print("Digit count :",iRet)

if __name__ == "__main__":
    main()