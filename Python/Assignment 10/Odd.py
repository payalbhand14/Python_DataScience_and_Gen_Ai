def Odd():
    No = int(input("Enter Number :"))

    for i in range(1,No+1,1):
        if i % 2 != 0:
            print(i)


def main():
    Odd()

if __name__ == "__main__":
    main()