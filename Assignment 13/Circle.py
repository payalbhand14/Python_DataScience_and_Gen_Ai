def CircleArea(radius,pi=3.14):
    Result = pi * radius * radius
    print("Area of Circle is :",Result)
    

def main():
    Radius = int(input("Enter Radius :"))

    CircleArea(Radius)

if __name__ == "__main__":
    main()