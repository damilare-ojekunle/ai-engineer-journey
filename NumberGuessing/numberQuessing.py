import random

high_scores = []

def main():
    play_again = True
    while play_again:
        numberOfAttempts()
        if input("Do you want to play again? (y/n): ").lower() == 'n':
            play_again = False
    

# Computer generate random from 0 and 100
def generateNumber():
    rand_number = random.randint(0,100)
    return rand_number
def playerGuesses():
    
    userInput = int(input("Enter your number: "))
    return userInput


def numberOfAttempts():
    global high_scores
    generatedNum = generateNumber()

    attempts = 0 
    max_attempts = 3
   
    while attempts < max_attempts:
        guess = playerGuesses()
        attempts += 1
        if guess > generatedNum:
            print(f"The {guess} number is higher ")
        elif guess < generatedNum:
            print(f"The {guess} number is lower ")
        else:
            print("Congratulations: You guessed the number")
            high_scores.append(attempts)
            return
    print("Out of attempt")
    print(f"The correct number was :{generatedNum} ")
    print(attempts)




main()

