def Reverse(no):
    iDigit = 0

    while(no > 0):
        if(no == 0):
            print(no)
        else:
            iDigit = no % 10
            print(iDigit,end = "")
            no = no // 10


def main():
    No = int(input("Enter number :"))

    Reverse(No)

if __name__ == "__main__":
    main()