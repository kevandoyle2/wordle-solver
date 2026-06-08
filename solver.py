# To get the words.txt file needed to run the solver, use this PowerShell command from within the repository:
# Invoke-WebRequest -Uri "https://raw.githubusercontent.com/tabatkins/wordle-list/main/words" -OutFile "words.txt"

wordList = 'words.txt'
key = "KEY: Black = b, Yellow = y, Green = g"

def checkBlackLetters(blacks, yellows, greens):

    for word in allWords:

        tempWord = list(word)

        for letter in blacks:

            if (letter in tempWord) and (letter not in yellows) and (letter not in greens):
                if word not in wordsToRemove:
                    wordsToRemove.append(word)

    #print()
    #print(blacks)
    #print()

def checkYellowLetters(yellows, indexes):

    for word in allWords:

        tempWord = list(word)
        i = 0

        while i < len(yellows):

            if (yellows[i] not in tempWord) or ( yellows[i] == tempWord[int(indexes[i])] ):
                if word not in wordsToRemove:
                    wordsToRemove.append(word)

            i += 1

    #print()
    #print(yellows)
    #print(indexes)
    #print()
    #print(temp)
    #print()

def checkGreenLetters(greens, indexes):

    for word in allWords:

        tempWord = list(word)
        i = 0

        while i < len(greens):

            if (greens[i] not in tempWord) or ( greens[i] != tempWord[int(indexes[i])] ):
                if word not in wordsToRemove:
                    wordsToRemove.append(word)

            i += 1

    #print()
    #print(greens)
    #print(indexes)
    #print()

# Algorithm to optimize the list of possible words
# Places words WITHOUT duplicate letters higher in the list in order to eliminate more letters with fewer guesses

def optimizeWordList(words):

    optimizedWords = []
    bestWords = []
    remainingWords = []

    for word in words:

        tempWord = list(word)

        if len(word) == len(set(tempWord)):
            bestWords.append(word)
        else:
            remainingWords.append(word)

    for word in bestWords:
        optimizedWords.append(word)

    for word in remainingWords:
        optimizedWords.append(word)

    return optimizedWords

# PROGRAM START

play = 'y'

while play == 'y':

    allWords = []
    wordsToRemove = []

    greenLetters = []
    greenIndexes = []
    yellowLetters = []
    yellowIndexes = []
    blackLetters = []

    # Create new list containing all words, without the new line character

    with open(wordList) as file:

        for word in file:

            word = word.rstrip('\n')
            allWords.append(word)

    guess = input('Enter your first guess: ')
    isRight = input('Was your guess right? y/n: ')

    while isRight == 'n':

        letters = list(guess)
        i = 0

        print()
        print(key)
        print()
        print('Based on the key above, enter the color of each letter of your guess.')
        print()

        for letter in letters:

            color = input("Was '" + letter + "' black, yellow, or green? ")

            while color != 'b' and color != 'y' and color != 'g':
                print("ERROR! Please enter only 'b', 'y', or 'g'...")
                color = input("Was '" + letter + "' black, yellow, or green? ")

            if color == 'b' and letter not in blackLetters:
                blackLetters.append(letter)
            elif color == 'y':
                yellowLetters.append(letter)
                yellowIndexes.append(str(i))
            elif color == 'g':
                greenLetters.append(letter)
                greenIndexes.append(str(i))

            i += 1

        checkBlackLetters(blackLetters, yellowLetters, greenLetters)
        checkYellowLetters(yellowLetters, yellowIndexes)
        checkGreenLetters(greenLetters, greenIndexes)

        for word in wordsToRemove:
            if word in allWords:
                allWords.remove(word)

        allWords = optimizeWordList(allWords)

        print()
        print('*OPTIMAL GUESSES*')
        print("Note: Words higher in the list shown below are statistically better guesses")
        print()
        print(allWords)
        print()

        guess = input('Enter your next guess: ')
        isRight = input('Was your guess right? y/n: ')

print()
print("You're so smart!")
play = input("Would you like to play again? y/n: ")
print()