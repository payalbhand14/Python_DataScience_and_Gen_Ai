def RectangleArea(no1,no2):
    Result = no1 * no2
    print("Area of rectangle is :",Result)
    

def main():
    No1 = int(input("Enter width :"))
    No2 = int(input("Enter length :"))

    RectangleArea(No1,No2)

if __name__ == "__main__":
    main()