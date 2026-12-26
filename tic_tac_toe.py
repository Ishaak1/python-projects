# 15. create a program to play tic-tac-toe with the computer, the pc chooses random moves

# EXAMPLE

#        |       |
#        |       |
#        |       |
# _______|_______|_______
#        |       |
#        |       |
#        |       |
# _______|_______|_______
#        |       |
#        |       |
#        |       |

# choose a position (x): 5

#        |       |
#        |       |  o
#        |       |
# _______|_______|_______
#        |       |
#        |   x   |
#        |       |
# _______|_______|_______
#        |       |
#        |       |
#        |       |

# choose a position (x): 9

#        |       |
#        |       |  o
#        |       |
# _______|_______|_______
#        |       |
#    o   |   x   |
#        |       |
# _______|_______|_______
#        |       |
#        |       |   x
#        |       |

# choose a position (x): 1

#        |       |
#    x   |       |  o
#        |       |
# _______|_______|_______
#        |       |
#    o   |   x   |
#        |       |
# _______|_______|_______
#        |       |
#        |       |   x
#        |       |

# You win, play again (y/n)?

# GUIDE:
# ------

# clear the screen before each round
# think about what the types should be for each variable in order to make using them easier (to simplify your code, and think about it more intuitively)
import os
import random as r

def clear_screen():

	os.system('cls')

def game_display(board):
	
	print("\n       |       |       ")
	print("       |       |       ")
	print(f"   {board["7"]}   |   {board["8"]}   |   {board["9"]}")
	print("       |       |       ")
	print("_______|_______|_______")
	print("       |       |       ")
	print("       |       |       ")
	print(f"   {board["4"]}   |   {board["5"]}   |   {board["6"]}")
	print("       |       |       ")
	print("_______|_______|_______")
	print("       |       |       ")
	print("       |       |       ")
	print(f"   {board["1"]}   |   {board["2"]}   |   {board["3"]}")
	print("       |       |       ")
	print("       |       |       \n")

# game_display(board)

def get_move(available, board):

	user = input("Player: ").strip()

	while user not in available:

		clear_screen()
		game_display(board)
		user = input("Choose an available position: ").strip()

	return user

def is_end(board):

	end = False

	if (board["7"] == board["4"] and board["4"] == board["1"] and board["1"] != " ") or (board["7"] == board["5"] and board["3"] == board["5"] and board["5"] != " ") or (board["7"] == board["8"] and board["9"] == board["8"] and board["8"] != " ") or (board["4"] == board["5"] and board["6"] == board["5"] and board["6"] != " ") or (board["1"] == board["2"] and board["3"] == board["1"] and board["3"] != " ") or (board["8"] == board["5"] and board["2"] == board["5"] and board["5"] != " ") or (board["9"] == board["6"] and board["3"] == board["6"] and board["6"] != " ") or (board["9"] == board["5"] and board["1"] == board["5"] and board["5"] != " "):

		end = True

	return end

def current_turn(player, available, board):

	if player == "x":
		
		position = get_move(available, board)
	
	elif player == "o":
		
		position = r.choice(available)

	available.remove(position)
	board[position] = player

	return board, available

def winner(play_again, board, i, player):

	if is_end(board):
		
		clear_screen()
		game_display(board)

		if player == "x":

			play_again = input("You win, try again (y/n)? ").lower().strip()

			while play_again != "y" and play_again != "n":
				
				clear_screen()
				game_display(board)
				play_again = input("You win, try again (y/n)? ").lower().strip()

		elif player == "o":
			
			play_again = input("You lose, try again (y/n)? ").lower().strip()

			while play_again != "y" and play_again != "n":				

				clear_screen()
				game_display(board)
				play_again = input("You lose, try again (y/n)? ").lower().strip()

	elif i == 8:
		
		clear_screen()
		game_display(board)
		play_again = input("It's a tie, try again (y/n)? ").lower().strip()
		
		while play_again != "y" and play_again != "n":				

			clear_screen()
			game_display(board)
			play_again = input("It's a tie, try again (y/n)? ").lower().strip()

	return play_again

def play_first(i):

	if i % 2 == 0:

		player = "x"

	elif i % 2 != 0:

		player = "o"

	return player

def gameplay():

	play_again = "y"

	while play_again == "y":
		
		board = {"1": " ", "2": " ", "3": " ", "4": " ", "5": " ", "6": " ", "7": " ", "8": " ", "9": " "}
		available = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
		clear_screen()
		game_display(board)

		for i in range(9):

			player = play_first(i)
			board, available = current_turn(player, available, board)
			play_again = winner(play_again, board, i, player)
			
			if is_end(board) or i == 8:

				break
			
			clear_screen()
			game_display(board)

gameplay()


