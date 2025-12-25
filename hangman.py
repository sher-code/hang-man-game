import random

# Step 1: Word list
word_list = ["python", "apple", "hangman", "banana", "computer"]

# Step 2: Choose a word
chosen_word = random.choice(word_list)

# Step 3: Display blanks
display = ['_'] * len(chosen_word)

# Step 4: Set lives
lives = 6

# Step 5: Game loop
while lives > 0 and '_' in display:
    guess = input("Guess a letter: ").lower()

    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        lives -= 1
        print(f"Wrong! You have {lives} lives left.")

    print("Word:", ' '.join(display))

# Step 6: Final result
if '_' not in display:
    print("🎉 Congratulations! You guessed the word.")
else:
    print(f"💀 Game over! The word was: {chosen_word}")




        
    
 