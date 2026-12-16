# 13. write a program that encodes a message into morse code and plays the corresponding audio message
# and also decodes a message from morse code into english text and reads the corresponding text message

# ensure that the input morse text only contains valid morse symbols, in cases where they don't then
# keep prompting the user until the input is in a correct form
# ensure that the input english text only contains valid alphabet, in cases where they don't then
# keep prompting the user until the input is in a correct form
# give the user a menu to choose between encoding and decoding, or exiting
# after completing the task, display the result and wait until they press ENTER, go back to the menu until they choose to exit



# EXAMPLE

# Input:
# ------
# message: hello


# Expected Output:
# ----------------
# . . . .   .   . _ . .   . _ . .   _ _ _
# *audio -> dit-dit-dit-dit ~ dit ~ dit-dah-dit-dit ~ dit-dah-dit-dit ~ dah-dah-dah-dah

# Input:
# ------
# code: -*** -*-- *


# Expected Output:
# ----------------
# bye
# *speak -> bye


# GUIDE:
# ------
# think about what the types should be for each variable in order to make using them easier (to simplify your code, and think about it more intuitively)
# choose between _ and - for dashes
# choose between . and * for dits
# choose a certain amount of seconds to use as a single tone unit (symbol separation, letter separation, word separation - e.g. 0.5 seconds)
# find a package to convert text to speech
# find a package to play audio files
from playsound3 import playsound
import time
import pyttsx3
import os

def clear_screen():

	os.system("cls")



# engine.setProperty("rate", 5000)
# playsound(r"C:\Users\ishaa\OneDrive\Documents\PYTHON\python-practice\dit.mp3")
# time.sleep(0.5)
# playsound(r"C:\Users\ishaa\OneDrive\Documents\PYTHON\python-practice\dit.mp3")
# time.sleep(0.5)
# playsound(r"C:\Users\ishaa\OneDrive\Documents\PYTHON\python-practice\dit.mp3")
# time.sleep(0.5)
# playsound(r"C:\Users\ishaa\OneDrive\Documents\PYTHON\python-practice\dit.mp3")
# time.sleep(1.5)
# playsound(r"C:\Users\ishaa\OneDrive\Documents\PYTHON\python-practice\dit.mp3")
# time.sleep(0.5)
# playsound(r"C:\Users\ishaa\OneDrive\Documents\PYTHON\python-practice\dit.mp3")


def convert_sentence_to_morse(sentence):

	morse_lut = {"a": ". -", "b": "- . . .", "c": "- . - .", "d": "- . .", "e": ".", "f": ". . - .", "g": "- - .", "h": ". . . .", "i": ". .", "j": ". - - -", "k": "- . -", "l": ". - . .", "m": "- -", "n": "- .", "o": "- - -", "p": ". - - .", "q": "- - . -", "r": ". - .", "s": ". . .", "t": "-", "u": ". . -", "v": ". . . -", "w": ". - -", "x": "- . . -", "y": "- . - -", "z": "- - . ."}
	morse = ""

	for i in range(len(sentence)):

		char = sentence.lower()[i]

		if char in morse_lut.keys() and i != (len(sentence) - 1):

			morse += morse_lut[char] + (" " * 3)

		elif char in morse_lut.keys() and i == (len(sentence) - 1):

			morse += morse_lut[char]

		elif char == " ":

			morse = morse[:len(morse) - 3]
			morse = morse + (" " * 6)

	return morse



# y = "Hi, Et"
# x = convert_sentence_to_morse(y)
# print(x)

def convert_morse_to_sentence(morse):

	letter_lut = {". -": "a", "- . . .": "b", "- . - .": "c", "- . .": "d",".": "e", ". . - .": "f", "- - .": "g", ". . . .": "h", ". .": "i", ". - - -": "j", "- . -": "k", ". - . .": "l", "- -": "m", "- .": "n", "- - -": "o", ". - - .": "p", "- - . -": "q", ". - .": "r", ". . .": "s", "-": "t", ". . -": "v", ". - -": "w", "- . . -": "x", "- . - -": "y", "- - . .": "z"}
	english = ""
	sentence = morse.split(" " * 6)

	for i in range(len(sentence)):

		word = sentence[i]
		word = word.split(" " * 3)

		for j in range(len(word)):

			char = word[j].strip()

			if char in letter_lut.keys() and ((j != (len(word) - 1) and i != (len(sentence) - 1)) or (j != (len(word) - 1) and i == (len(sentence) - 1)) or (j == (len(word) - 1) and i == (len(sentence) - 1))):

				english += letter_lut[char]

			elif char in letter_lut.keys() and j == (len(word) - 1) and i != (len(sentence) - 1):

				english += letter_lut[char] + " "

	return english

def convert_morse_to_audio(morse):

	for i in morse:

		if i == ".":

			playsound(r"C:\Users\ishaa\OneDrive\Documents\PYTHON\python-practice\dit.mp3")

		elif i == "-":

			playsound(r"C:\Users\ishaa\OneDrive\Documents\PYTHON\python-practice\dash.mp3")

		elif i == " ":

			time.sleep(0.01)

# x = ". . . .                    . .                                                            .                    -"
# convert_morse_to_audio(x)
# print(y)

def convert_english_to_audio(morse):

	english = convert_morse_to_sentence(morse)

	audio = pyttsx3.init()
	audio.say(english)
	audio.runAndWait()

# x = ". . . .   . .      .   -"
# convert_english_to_audio(x)

def is_morse(char):

	morse_letters = [". -", "- . . .", "- . - .", "- . .",".", ". . - .", "- - .", ". . . .", ". .", ". - - -", "- . -", ". - . .", "- -", "- .", "- - -", ". - - .", "- - . -", ". - .", ". . .", "-", ". . -", ". - -", "- . . -", "- . - -", "- - . ."]
	is_morse_code = True

	split_morse_sentence = char.split(" " * 6)

	for word in split_morse_sentence:

		split_morse_words = word.split(" " * 3)

		for letter in split_morse_words:

			if letter not in morse_letters:

				is_morse_code = False

	return is_morse_code

def get_user_morse_code():

	morse = input("Enter morse code: ")
	is_morse_code = is_morse(morse)

	while not is_morse:

		morse = input("Enter valid morse code: ")
		is_morse_code = is_morse(morse)

	return morse

# x = get_user_morse_code()
# morse = get_user_morse_code()
# x = convert_morse_to_sentence(morse)
# print(x)

def get_user_sentence():

	english = input("Enter a sentence: ")
	is_morse_code = is_morse(english)

	while is_morse_code:

		english = input("Enter a valid sentence: ")
		is_morse_code = is_morse(english)

	return english

# sentence = get_user_sentence()
# x = convert_sentence_to_morse(sentence)
# print(x)
# # y = ". a"
# x = is_a_morse_char(y)
# print(x)
def get_user_option():

	available = ["1", "2", "3"]
	choose = input("Select an option: ").strip()

	while choose not in available:

		choose = input("Select an available option: ").strip()

	return choose

# x = is_available()
# print(x)

def display_menu():

	print("\n1. Convert english to morse: ")
	print("2. Translate morse to english: ")
	print("3. Exit\n")


def select_option(choose, done):

	if choose == "1":

		sentence = get_user_sentence().strip()
		morse = convert_sentence_to_morse(sentence)
		clear_screen()
		print(morse)
		print()
		convert_morse_to_audio(morse)
		input("Press Enter to continue...")

	elif choose == "2":

		morse = get_user_morse_code().strip()
		sentence = convert_morse_to_sentence(morse)
		clear_screen()
		print(sentence)
		print()
		convert_english_to_audio(morse)
		input("Press Enter to continue...")
	
	elif choose == "3":

		done = True

	return done

# x = select_option(done)


def main():

	display_menu()
	choose = get_user_option()
	clear_screen()
	done = False
	done = select_option(choose, done)
	clear_screen()

	while not done:

		display_menu()
		choose = get_user_option()
		clear_screen()
		done = False
		done = select_option(choose, done)
		clear_screen()
main()