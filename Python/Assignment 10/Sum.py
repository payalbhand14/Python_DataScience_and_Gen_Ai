def Sum():
    No = int(input("Enter number :"))

    Sum = 0

    for i in range(1,No+1,1):
        Sum = Sum + i
        
    print(Sum)

def main():
    Sum()

if __name__ == "__main__":
    main()
