import random
stages = [
    # 0 (Full hangman – Game Over)
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / \\
     |
    --------
    """,

    # 1
    """
     ------
     |    |
     |    O
     |   /|\\
     |   /
     |
    --------
    """,

    # 2
    """
     ------
     |    |
     |    O
     |   /|\\
     |
     |
    --------
    """,

    # 3
    """
     ------
     |    |
     |    O
     |   /|
     |
     |
    --------
    """,

    # 4
    """
     ------
     |    |
     |    O
     |    |
     |
     |
    --------
    """,

    # 5
    """
     ------
     |    |
     |    O
     |
     |
     |
    --------
    """,

    # 6 (No hangman – Start)
    """
     ------
     |    |
     |
     |
     |
     |
    --------
    """
]

   


word_list=["mango", "apple","orange"]
chosen_word=random.choice(word_list)
print(chosen_word)
placeholder=""
word_length=len(chosen_word)
for position in range(word_length):
    placeholder += "-"
print(placeholder)
game_over = False
correct_letter=[]
lives=6
while not game_over:
    guess=input("Guess a letter").lower()
    display=""
    print(guess)
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letter.append(guess)

        elif letter in correct_letter:
            display += letter
        else:
            display += "_"
    print(display)

    if guess not  in chosen_word:
        lives -= 1
        print(f"you guessed{guess},that's not in the word.you lose a life,")
        if lives ==0:
            game_over=True
            print("you lose")

    if "_" not in display:
        game_over = True
        print("you win")
    print(stages[lives])
