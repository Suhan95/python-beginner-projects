import random as rm
def number_guessing_game():
    print("\n=======NUmber Guessing Game=======")
    print("Total Number of Attempts : 6")
    n=rm.randint(1,50)
    print("I have selected a number between 1 and 100")


    for i in range(6,0,-1):
        guess_no=int(input("\nEnter a number between 1 t 50 : "))
        if guess_no>n:
            print("\nToo high! Try again.")
        elif guess_no<n:
            print("\nToo Low! Try Again.")
        else:
            print("Congratulations!\n You guessed the number correctly.")
            break
        print(i-1,"attempts Remaining")
    return n


if __name__=="__main__":
    while True:
        n= number_guessing_game()
        print("The Selected Number is : ",n)
        ans=input("\nDo you want to play Again(y/n)? : ")
        if ans.lower()!='y':
            print("\nThanks for playing.....\n")
            break
   




