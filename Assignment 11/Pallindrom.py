def Pallindrom(no):
    Reverse = 0
    Temp = no

    while no > 0:
        Digit = no % 10
        Reverse = (Reverse * 10) + Digit
        no = no // 10

    if Temp == Reverse:
        print("It is pallindrom")
    else:
        print("It is not a pallindrom")        


def main():
   No = int(input("Enter number :"))

   Pallindrom(No)

if __name__ == "__main__":
    main()