# 7. Create a program that plays the game hangman

# *************************************************************
# 1. Enter single letters that you think may exist in the word
# 2. You only have 8 attempts in case you guess incorrectly
# 3. Or alternatively, you can also guess the entire word
# *************************************************************

# Here's a 10 letter word

# ========================
#   8 attempts remaining  
# ========================

# _ _ _ a _ _ r i _ _

# Your guess: 

# ---------------------------------------------------------------------------------------

# EXAMPLE game flow

# ========================
#   8 attempts remaining  
# ========================

# _ _ _ a _ _ r i _ _

# Your guess: a

# (clear screen)

# ========================
#   8 attempts remaining  
# ========================

# _ a _ a _ _ r i _ _

# Your guess: python

# (clear screen)

# ========================
#   7 attempts remaining  
# ========================

# _ a _ a _ _ r i _ _

# Your guess: 

# ...

# You win, it took you 5 attempts

# OR

# You lose, the word is Javascript

# GUIDE:
# ------
# - clear the screen for every new round
import random
from wonderwords import RandomWord
import os

def clear_screen():

	os.system('cls')

def save_blank_spaces_and_letters(word):

	hidden_items = {}

	for index in range((len(word) + 1) // 2):

		random_index = random.randint(0, len(word) - 1)

		while random_index in hidden_items.keys():

			random_index = random.randint(0, len(word) - 1) 

		hidden_items[random_index] = word[random_index]

	return hidden_items

def display_row(word, hidden_items):

	row = ""

	for index in range(len(word)):

		letter = word[index]

		if index == len(word) - 1 and index in hidden_items.keys():

			row += "_"

		elif index == len(word) - 1 and index not in hidden_items.keys():

			row += letter

		elif index != len(word) - 1 and index in hidden_items.keys():

			row += "_ "

		else:

			row += letter + " "

	return row
	# print(row)

def attempts_remaining(attempts):

	print("=" * 19)
	print(f"  {attempts} attempts left  ")
	print("=" * 19)
	print()

def remove_letters(hidden_items, guess):

	length = len(hidden_items)
	hidden_items_dup = hidden_items.copy()

	for key, value in hidden_items_dup.items():

		if guess == value:

			hidden_items.pop(key)

	return hidden_items

def hangman():

	attempts = 8
	tries = 0
	words = RandomWord()
	word = words.word()
	print(f"Here's a {len(word)} letter word\n")
	done = False
	hidden_items = save_blank_spaces_and_letters(word)

	while not done:

		attempts_remaining(attempts)
		hidden_items_length = len(hidden_items)
		row = display_row(word, hidden_items)
		print(row)
		print()

		if attempts == 0:

			done = True
			print(f"You lose, the word is {word}")

		elif hidden_items_length != 0:

			guess = input("Guess a letter or the whole word: ").lower().strip()
			guess_length = len(guess)
			clear_screen()

			if guess == word and guess_length > 1:

				tries += 1
				done = True

				if tries == 1:
				
					print(f"You win, it took you {tries} try.")

				elif tries > 1:
				
					print(f"You win, it took you {tries} tries.")

			elif guess != word and guess_length > 1:

				tries += 1
				attempts -= 1

			elif guess in hidden_items.values() and guess_length == 1:

				tries += 1
				hidden_items = remove_letters(hidden_items, guess)

			elif guess not in hidden_items.values() and guess_length == 1:

				attempts -= 1
				tries += 1

		elif hidden_items_length == 0:

			tries += 1

			if tries == 1:
				
				print(f"You win, it took you {tries} try.")

			elif tries > 1:
				
				print(f"You win, it took you {tries} tries.")
			
			done = True

hangman()


