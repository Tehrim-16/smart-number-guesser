def binary_search_guesser():

    print("="*50)
    print("NUMBER GUESSING GAME")
    print("Think of a number between 1 and 100")
    print("I'll try to guess it!")
    print("="*50)

    input("press ENTER when you're ready... ")

    low = 1
    high = 100
    attempts = 0
    guesses = []

    while low<=high:
        guess = (low+high)//2
        attempts +=1
        guesses.append(guess)

        print(f"\nAttempt #{attempts}")
        print(f"My guess is:{guess}")

        print("Options:")
        print("1.Too HIGH")
        print("2.TOO LOW")
        print("3.CORRECT!")

        while True:
            try:
                response = int (input ("Enter your choice:"))
                if response not in [1,2,3]:
                    print("Please enter 1,2, or 3")
                    continue
                break
            except ValueError:
                print("Please enter a number (1,2 or 3)")


        if response == 3:
            print(f"\n Awesome! i guessed your number {guess} in {attempts} attempts!")
            print(f"My guesses were: {guesses}")
            return attempts
            
        elif response == 1:
            print(f"Okay, {guess} is too HIGH. I'll go lower...")
            high = guess - 1

        elif response == 2: 
            print(f"Okay, {guess} is too LOW. I'll go higher...")
            low = guess + 1


        print(f"Search range is now: {low} to {high}")

    print("\n Hmm... I couldn't guess your number")
    print("Did you give consistent feedback?")
    return None
        
if __name__=="__main__":
    binary_search_guesser()