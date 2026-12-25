def Reverse(no):

    for i in range(no,0,-1):
        print(i,end=" ")

def main():
    No = int(input("Enter first number : "))

    Reverse(No)
   

if __name__ == "__main__":
    main() 