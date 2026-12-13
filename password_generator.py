# 9. write a cli program that generates and manage passwords, you need to save them to a text file so that they're still there the next time you open the program
#
# the app should allow the user to automatically create a password for a specific account and choose the length of the password
# list out all saved passwords for all accounts
# provide password for a specific account
# edit a password and/or an account
# remove a password
# manually input an already existing password for an account
# all of the above also needs to be applied to the text file that you save in your folder
# search for passwords for a specific account

# helpful videos
# --------------
# https://www.youtube.com/watch?v=4mX0uPQFLDU&list=TLPQMDIwOTIwMjWV6qXsRHJJ8Q&index=6
# https://www.youtube.com/watch?v=P2q_Fq_VLwc&list=TLPQMDIwOTIwMjWV6qXsRHJJ8Q&index=8
# https://www.youtube.com/watch?v=Uh2ebFW8OYM&list=TLPQMDIwOTIwMjWV6qXsRHJJ8Q&index=10

import random as rd

import os

def clear_screen():

    os.system("cls")

def collect_information():

	accounts_and_passwords = {}

	with open("passwords.txt", "r") as file:

		lines = file.readlines()
		
		for line in lines:

			new_line_removed = line.replace("\n", "")
			account = new_line_removed.split(": ")
			accounts_and_passwords[account[0]] = account[1]
	
	return accounts_and_passwords
 
def generate_password():
	
	accounts_and_passwords = collect_information()
	account = input("Enter the name of an account: ").title().strip()

	while account in accounts_and_passwords.keys():

		account = input("Enter the name of a non existing account: ").title().strip()

	characters = "ABCDEFGHIJKLMOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()_+-=~`}{[]|;:'<>,./?"
	length_of_password = input("Input the length of the password (5 - 30): ").strip()
	is_number = True
	is_in_range = True

	if not length_of_password.isdigit():

		is_number = False

	if is_number:

		if int(length_of_password) < 5 or int(length_of_password) > 30:

			is_in_range = False

	while not is_number or not is_in_range:
		
		length_of_password = input("Input the length of the password (5 - 30): ").strip()
		is_number = True
		is_in_range = True

		if not length_of_password.isdigit():

			is_number = False

		if is_number:

			if int(length_of_password) < 5 or int(length_of_password) > 30:

				is_in_range = False

	length = int(length_of_password)

	password = ""

	for char in range(length):

		password += rd.choice(characters)

	accounts_and_passwords[account] = password

	with open("passwords.txt", "a") as file:

		file.write(account + ": " + password + "\n")

def list_out_passwords():

	with open("passwords.txt", "r") as file:

		file = file.read()
		print(file)

def save_a_new_password():

	accounts_and_passwords = collect_information()
	account = input("Enter the name of an account: ").title().strip()

	while account in accounts_and_passwords.keys():

		account = input("Enter the name of a non existing account: ").title().strip()

	password = input("Input a 5 - 30 character password: ").replace(" ", "").strip()

	while len(password) < 5 or len(password) > 30:

		password = input("Input a 5 - 30 character password: ").replace(" ", "").strip()

	with open("passwords.txt", "a") as file:

		file.write(account + ": " + password + "\n")

	accounts_and_passwords[account] = password


def edit_password_or_account():

	accounts_and_passwords = collect_information()
	edit_options = {}
	count = 0
	numbers = []

	for key in accounts_and_passwords.keys():

		count += 1
		numbers.append(str(count))
		edit_options[str(count)] = key
		print(f"{count}. {key}")

	edit  = input("Enter the number you would like to edit: ").strip()

	while edit not in numbers:

		edit = input("Enter a valid number you would like to edit: ").strip()

	account_name = edit_options[edit]
	account_password = accounts_and_passwords[account_name]

	dup_accounts_and_passwords = accounts_and_passwords.copy()

	for key, value in dup_accounts_and_passwords.items():

		if account_name == key:

			new_key = input("Enter a new account name or press Enter to leave unedited: ").title().strip()
			
			if new_key != "":

				current_password = accounts_and_passwords.pop(account_name)
				accounts_and_passwords[new_key] = current_password				

			new_value = input("Enter a new password or press Enter to leave unedited: ").strip().replace(" ", "")
			
			if new_value != "":

				accounts_and_passwords[key] = new_value

			write_to_file(accounts_and_passwords)

			break

def remove_account_and_password():

	accounts_and_passwords = collect_information()
	list_out_passwords()

	account_to_remove = input("Enter the account for account-password pair you'd like to remove or press Enter to do nothing: ").title().strip()
	
	while account_to_remove != "" and account_to_remove not in accounts_and_passwords.keys():

		account_to_remove = input("Enter the account for a valid account-password pair you'd like to remove or press Enter to do nothing: ").title().strip()

	if account_to_remove == "":

		print("Nothing was removed")

	else:

		print(f"You removed {account_to_remove}: {accounts_and_passwords[account_to_remove]}")
		accounts_and_passwords.pop(account_to_remove)

		write_to_file(accounts_and_passwords)

def write_to_file(accounts_and_passwords):

	with open("passwords.txt", "w") as file:

		for key, value in accounts_and_passwords.items():

			file.write(key + ": " + value + "\n")
			print(f"{key} = {value}")

def display_menu():

	print("\n1. Generate password")
	print("2. List out passwords")
	print("3. Save a new password")
	print("4. Edit account or password")
	print("5. Remove account and password")
	print("6. Exit\n")

def select_option(option):
    
    done = False
    
    if option == "1":

        clear_screen()
        generate_password()
        input("Press Enter to continue...")

    elif option == "2":

        clear_screen()
        list_out_passwords()
        input("Press Enter to continue...")

    elif option == "3":

        clear_screen()
        save_a_new_password()
        input("Press Enter to continue...")

    elif option == "4":

        clear_screen()
        edit_password_or_account()
        input("Press Enter to continue...")

    elif option == "5":

        clear_screen()
        remove_account_and_password()
        input("Press Enter to continue...")

    elif option == "6":

        done = True
        input("Press Enter to continue...")

    return done

def validate_option():
    
    options = ["1", "2", "3", "4", "5", "6"]
    clear_screen()
    display_menu()
    option = input("Select an option: ").strip()

    while option not in options:

        clear_screen()
        display_menu()
        option = input("Select an available option: ").strip()

    return option

def main():

    done = False

    while not done:

    	option = validate_option()
    	done = select_option(option)

main()






























