def DisplayGrade(no):
    if(no >= 75 and no <= 100):
        print("Distinction")
    elif(no >= 60 and no < 75 ):
        print("First Class")
    elif(no >= 50 and no < 60):
        print("Second Class") 
    else:
        print("Fail")            


def main():
    Marks = int(input("Enter Marks :"))

    DisplayGrade(Marks)

if __name__ == "__main__":
    main()