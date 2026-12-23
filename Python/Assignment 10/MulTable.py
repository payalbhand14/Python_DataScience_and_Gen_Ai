def MultTable():
    No = int(input("Enter number :"))

    for i in range(1,11,1):
        Table = No * i
        print(Table)
    

def main():
    MultTable()

if __name__ == "__main__":
    main()