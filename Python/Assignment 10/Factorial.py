def Factorial():
    No = int(input("Enter number :"))

    Fact = 1

    for i in range(1,No+1,1):
        Fact = Fact * i

    print(Fact)

def main():
    Factorial()

if __name__ == "__main__":
    main()