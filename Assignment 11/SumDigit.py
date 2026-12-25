def SumDigit(no):
    iSum = 0
    iDigit = 0

    while no > 0:
        iDigit = no % 10
        iSum = iSum + iDigit
        no = no // 10

    return iSum

def main():
    iRet = 0

    No = int(input("Enter number :"))

    iRet = SumDigit(No)
    print("Addition of digit :",iRet)

if __name__ == "__main__":
    main()