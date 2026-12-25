def Addition(no1,no2):
    sum = no1 + no2
    print("Addition is :",sum)

def Substraction(no1,no2):
    sub = no1 - no2
    print("Substraction is :",sub)

def Multiplication(no1,no2):
    mul = no1 * no2
    print("Multiplication is :",mul)

def Division(no1,no2):
    Div = no1 // no2
    print("Division is :",Div)


def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Addition(No1,No2)

    Substraction(No1,No2)
    
    Multiplication(No1,No2)
    
    Division(No1,No2)

if __name__ == "__main__":
    main() 