def CheckGreater():
    No1 = int(input("enter first number :"))
    No2 = int(input("Enter second number :"))

    if(No1 > No2):
        print(No1, "is grater")
    else:
        print(No2, "is greater")    

def main():
    CheckGreater()

if __name__ == "__main__":
    main()