import os

def clear_screen():

    os.system("cls")

def decimal_to_binary(number):

	integer = number
	binary = ""

	while integer > 0:

		remainder = integer % 2

		if remainder != 0:

			binary = "1" + binary

		else:

			binary = "0" + binary

		integer = integer // 2

	return binary

def binary_to_decimal(binary):

	value = 0
	
	for index in range(len(binary)):

		backwards = -1 * (index + 1)
		exponent = 1 * 2**index

		if binary[backwards] == "1":

			value += exponent

	return value

def decimal_to_hex(number):

	integer = number
	hexadecimal = ""
	hex_version = {10: "A", 11: "B", 12: "C", 13: "D", 14: "E", 15: "F"}

	while integer > 0:

		remainder = integer % 16

		if remainder >= 0 and remainder < 10:

			hexadecimal = str(remainder) + hexadecimal

		else:

			hexadecimal = hex_version[remainder] + hexadecimal

		integer = integer // 16

	return hexadecimal
 
def hex_to_decimal(hex_value):

	decimal = 0
	hex_version = {"A": 10,"B": 11, "C": 12, "D": 13, "E": 14, "F": 15}

	for index in range(len(hex_value)):

		backwards = -1 * (index + 1)
		base_value = 16 ** index
		value = hex_value[backwards]

		if hex_value[backwards].isdigit():

			decimal += int(value) * base_value

		else:

			decimal += hex_version[value.upper().strip()] * base_value

	return decimal

def binary_to_hex(binary):

	decimal = binary_to_decimal(binary)
	hex_value = decimal_to_hex(decimal)

	return hex_value

def hex_to_binary(hex_value):

	decimal = hex_to_decimal(hex_value)
	binary = decimal_to_binary(decimal)

	return binary

def is_binary(number):

	is_a_binary_num = True

	for value in number:

		if value != "1" and value != "0":

			is_a_binary_num = False
			break

	return is_a_binary_num 

def is_decimal(number):

	is_a_number = True

	for value in number:

		if not value.isdigit():

			is_a_number = False
			break

	return is_a_number

def is_hex(number):

	is_a_hex_value = True
	hex_values = "0123456789ABCDEF"

	for value in number:

		if value not in hex_values:

			is_a_hex_value = False
			break

	return is_a_hex_value

def display_menu():
	
	print("1. Decimal to Binary")
	print("2. Binary to Decimal")
	print("3. Decimal to Hexadecimal")
	print("4. Hexadecimal to Decimal")
	print("5. Binary to Hexadecimal")
	print("6. Hexadecimal to Binary")
	print("7. Exit\n")

def select_function(option, done):

	if option == "1":

		clear_screen()
		decimal = input("Enter a number: ").strip()

		while not is_decimal(decimal):

			decimal = input("Enter a valid number: ").strip()

		decimal = int(decimal)
		binary = decimal_to_binary(decimal)
		print(binary)
		input("Press Enter to continue...")

	elif option == "2":
		
		clear_screen()
		binary = input("Enter a binary value: ").strip()

		while not is_binary(binary):

			binary = input("Enter a valid binary value(1 or 0): ").strip()

		decimal = binary_to_decimal(binary)
		print(decimal)
		input("Press Enter to continue...")

	elif option == "3":

		clear_screen()
		decimal = input("Enter a number: ").strip()

		while not is_decimal(decimal):

			decimal = input("Enter a valid number: ").strip()

		decimal = int(decimal)
		hexadecimal = decimal_to_hex(decimal)
		print(hexadecimal)
		input("Press Enter to continue...")

	elif option == "4":

		clear_screen()
		hexadecimal = input("Enter a Hexadecimal value: ").upper().strip()

		while not is_hex(hexadecimal):

			hexadecimal = input("Enter a valid Hexadecimal value(0-9 and A-F): ").upper().strip()

		decimal = hex_to_decimal(hexadecimal)
		print(decimal)
		input("Press Enter to continue...")

	elif option == "5":

		clear_screen()
		binary = input("Enter a binary value: ").strip()

		while not is_binary(binary):

			binary = input("Enter a valid binary value(1 or 0): ").strip()

		hexadecimal = binary_to_hex(binary)
		print(hexadecimal)
		input("Press Enter to continue...")

	elif option == "6":

		clear_screen()
		hexadecimal = input("Enter a Hexadecimal value: ").upper().strip()

		while not is_hex(hexadecimal):
			
			hexadecimal = input("Enter a valid Hexadecimal value(0-9 and A-F): ").upper().strip()

		binary = hex_to_binary(hexadecimal)
		print(binary)
		input("Press Enter to continue...")

	elif option == "7":
		
		clear_screen()
		done = True

	return done

def select_option():

	option = input("Select an option: ").strip()
	options = ["1", "2", "3", "4", "5", "6", "7"]

	while option not in options:

		clear_screen()
		display_menu()
		option = input("Select a valid option: ").strip()

	return option

def main():

	done = False

	while not done:
		
		clear_screen()
		display_menu()
		option = select_option()
		done = select_function(option, done)

main()