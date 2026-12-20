from caesar_cipher_encrypt import encrypt
from caesar_cipher_decrypt import decrypt
import os

def clear_screen():

    os.system("cls")

def display_menu():

	print("\n1. Encrypt message")
	print("2. Decrypt message")
	print("3. Exit\n")

def select_function(option, done):

	if option == "1":

		clear_screen()
		message = input("Enter a message to encrypt: ").strip()
		shift = get_shift()
		encrypted = encrypt(message, shift)
		print(encrypted)
		input("Press Enter to continue...")

	elif option == "2":

		clear_screen()
		message = input("Enter a message to decrypt: ")
		shift = get_shift()
		decrypted = decrypt(message, shift)
		print(decrypted)
		input("Press Enter to continue...")

	elif option == "3":

		clear_screen()
		done = True

	return done

def get_shift():

	shift = input("Enter shift amount: ").replace(" ", "")
	shift = shift.lstrip("+")
	shift = shift.lstrip("-")
	is_number = shift.isdigit()

	while not is_number:

		shift = input("Enter a valid shift amount: ").replace(" ", "")
		shift = shift.lstrip("+")
		shift = shift.lstrip("-")
		is_number = shift.isdigit()

	# shouldn't change the type of any variable e.g. x = "python" --> x = 99
	key = int(shift)
	return key

def select_option():

	options = ["1", "2", "3"]
	option = input("\nSelect an option: ").strip()

	while option not in options:

		clear_screen()
		option = input("Select a valid option: ").strip()

	return option

def main():

	clear_screen()
	display_menu()
	done = False

	while not done:
	
		clear_screen()
		display_menu()
		option = select_option()
		done = select_function(option, done)

main()