"""
Bagles, is deductive logic game where you guess a number based on the clues.
"""
import random

NUM_DIGITS=3
MAX_GUESSES=10

def main():
    print('''###### Bagles, a deductive logic game ######
          
I am thinking of a {}-digit number with no repeated digits.
Try to guess what it is. Here are some clues...:
When i say :           That means:
    Pico               One digit is correct but in the wrong Position.
    Fermi              One digit is correct and in the right position.
    Bagles             No digit is correct.

For example, if the secret number was 248 and your guess was 843, the clues would be Fermi Pico.'''.format(NUM_DIGITS))
    
    while True: #Main game Loop
        secretNum=getSecretNum()
        print('I have thought up a number.')
        print('You have {} gusses to get it.'.format(MAX_GUESSES))
        
        numGuess=1
        while numGuess<=MAX_GUESSES:
            guess=''
            while len(guess)!=NUM_DIGITS or not guess.isdecimal():
                print('Guess #{}: '.format(numGuess))
                guess=input('> ')
                
            clues=getClues(guess, secretNum)
            print(clues)
            numGuess+=1
            
            if guess== secretNum:
                break # they're correct, so break out this loop.
            if numGuess>MAX_GUESSES:
                print('You ran out of guesses')
                print('The answer was {}.'.format(secretNum))
        
        # Ask player if they want to play again...
        print('Do you want to play again? (yes or no)')
        if not input('> ').lower().startswith('y'):
            break
    print('Thanks for Playing!..')



# Method for Secret Number Generation...
def getSecretNum():
    """ Returns a String made up of NUM_DIGITS unique random digits."""
    numbers=list('0123456789') #Creates a list of digits 0 to 9
    random.shuffle(numbers) #shuffles them into random order
    
    #Get the first NUM_DIGITS digit in the list for the secret number:
    secretNum=''
    for i in range(NUM_DIGITS):
        secretNum+=str(numbers[i])
    return secretNum

# Method for Giving Clues...
def getClues(guess, secretNum):
    """ Return a string with the pico, fermi, bagels clues for guess and secret number pair."""
    if guess==secretNum:
        return "You Got It 'Hurray!'"
    clues=[]
    
    for i in range(len(guess)):
        if guess[i]==secretNum[i]:
            # A correct digit is in a correct place.
            clues.append('Fermi')
        elif guess[i] in secretNum:
            # A correct difit is in a incorrect place.
            clues.append('Pico')
    if len(clues)==0:
        return 'Bagels' # There are no correct digits at all.
    else:
        # Sort the clues into alphabetical order so their original order doesn't give information away.
        clues.sort()
        # make a single string from the list of string clues.
        return ' '.join(clues)
    
# If the program is run(instead of imported), run the game:
if __name__=='__main__':
    main()