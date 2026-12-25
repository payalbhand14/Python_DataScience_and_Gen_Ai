def CheckVowel(Alph):

    if(Alph == 'A'or Alph == 'E'or Alph == 'I'or Alph == 'O'or Alph == 'U'
       or Alph == 'a'or Alph == 'e'or Alph == 'i'or Alph == 'o'or Alph == 'u'):
        print("Vowel")
    else:
        print("consonant")    



def main():
    letter =input("Enter character : ")

    CheckVowel(letter)

if __name__ == "__main__":
    main()