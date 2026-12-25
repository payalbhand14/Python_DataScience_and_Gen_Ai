def Perfect(no):
    sum = 0
    for i in range(1,no//2+1):
        if(no % i == 0):
            sum = sum + i

    return sum == no            


def main():
    No = int(input("Enter Number :"))

    Result = Perfect(No)

    if(Result == True):
        print("Perfect")
    else:
        print("Not perfect")

    

if __name__ == "__main__":
    main()