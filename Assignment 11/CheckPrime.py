def CheckPrime(No):
    iCnt = 0
    for i in range(1,No,1):
        if No % i == 0:
            iCnt += 1
    if(iCnt == 1):
        return False    
    else:
        return True


def main():
    iRet = 0
    no = int(input("Enter number :"))

    iRet = CheckPrime(no)
    if(iRet == False):
        print("It is prime number")
    else:
        print("It is not prime number")    

if __name__ == "__main__":
    main()