def Factor(no):

    for i in range(1,no+1,1):
        if(no % i == 0):
            print(i,end=" ")   


def main():
    No = int(input("Enter number : "))

    Factor(No)

if __name__ == "__main__":
    main()    