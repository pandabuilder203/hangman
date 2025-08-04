import random, time, sys, os
from word_list import *
from game_board import *
from start_Graphics import *

"""
game board
-------------------
|                |
|                |
|                O
|              / | \\
|                |
|               / \\
|
|
|
|
|__________________________
Score : 00        Lives : 7
Secret Word : _______
[Guessed letters]

Game over conditions
 - too many failed guesses

Game loop
 - prompt for guess
 - check guess
 	- confirm its a letter, error if not
  	- confirm its a single letter or more
		- single letter, check if in word
  		- more letter, check if it is the word
 - correct guess
 	- score + 10 
    - update word readout to show correct letters
 - incorrect guess
 	- guess counter + 1
    - update game board, add body part to stickman
 - game over 
 	- update game board
  		- show full word
		- show guesses
  		- show score
"""



def print_slowly(text):
	for x in text:
		print(x, end=''),
		sys.stdout.flush()
		time.sleep(0.5)


def print_slowly_faster(text):
	for x in text:
		print(x, end=''),
		sys.stdout.flush()
		time.sleep(0.25)


def print_slowly_super_fast(text):
	for x in text:
		print(x, end=''),
		sys.stdout.flush()
		time.sleep(0.002)


# select random word for game
game_word = random.choice(word_list)
hidden_word = len(game_word) * "_"
letter_count = len(game_word)
# set initial score
score = 0
# set initial guess and lives count
guess_counter = 0
lives = 7
# create list to hold guessed values
guess_tracker = []


def splash_screen():
	# show game word before new game
	#print(game_word) # removed for prod
	#time.sleep(5)
	os.system('clear')
	graphic = []
	for i in splash_graphics.keys():
		graphic.append(i)
	select = random.choice(graphic)
	print_slowly_super_fast(splash_graphics.get(select))
	time.sleep(7.5)
	os.system('clear')
	start_screen()
	pass


def start_screen():
	graphic = []
	for i in start_graphics.keys():
		graphic.append(i)
	select = random.choice(graphic)
	print_slowly_super_fast(start_graphics.get(select))
	time.sleep(7.5)
	os.system('clear')
	choose_difficulty()
	# game_screen()
	pass


def win_screen():
	graphic = []
	for i in win_graphics.keys():
		graphic.append(i)
	time.sleep(1.25)
	os.system('clear')
	print(list(game_board.values())[guess_counter])
	print(f"Score : {score}      Lives : {lives}")
	print(f"Secret Word : {game_word.capitalize()}")
	time.sleep(3)
	os.system('clear')
	select = random.choice(graphic)
	print_slowly_super_fast(win_graphics.get(select))
	time.sleep(7.5)
	pass


def lose_screen():
	graphic = []
	for i in lose_graphics.keys():
		graphic.append(i)
	time.sleep(1.25)
	os.system('clear')
	print(list(game_board.values())[guess_counter])
	print(f"Score : {score}      Lives : {lives}")
	print(f"Secret Word Was : {game_word.capitalize()}")
	time.sleep(4)
	os.system('clear')
	select = random.choice(graphic)
	print_slowly_super_fast(lose_graphics.get(select))
	time.sleep(7.5)
	pass

def choose_difficulty():
	global lives, difficulty
	difficulty = input("Choose a difficulty (Easy, Medium, Hard) : ").lower()
	if difficulty in ["easy", "e"]:
		lives = 10
	elif difficulty in ["medium", "m"]:
		lives = 7
	elif difficulty in ["hard", "h"]:
		lives = 4
	elif difficulty in ["extreme", "ex"]:
		lives = 2
	else:
		print("Invalid Input, select a difficulty")
		time.sleep(2)
		os.system('clear')
		choose_difficulty()
	game_screen()

def game_screen():
	global score, guess_counter, lives, hidden_word, game_word, letter_count, guess_tracker, difficulty
	num_guess = lives
	print(num_guess)
	time.sleep(3)
	# game loop
	while True:
		# win condition
		if hidden_word == game_word:
			win_screen()
			break
		# lose condition
		if guess_counter >= num_guess:
			lose_screen()
			break
		# game board
		time.sleep(1.25)
		os.system('clear')
		print(list(game_board.values())[guess_counter])
		print(f"Score : {score}      Lives : {lives}")
		print(f"Secret Word : {hidden_word.capitalize()}")
		print(list(guess_tracker))
		guess = input("What's your guess?\n>").lower().strip()
		# game logic
		if len(guess) == 1:
			if guess in guess_tracker:
				print("You already guessed that.")
				continue
			else:
				pass
			if guess in game_word:
				for ct in range(letter_count):
					if (game_word[ct] == guess):
						score += 10
						hidden_word = hidden_word[:ct] + guess + hidden_word[ct + 1:]
				print("Good Guess!")
			else:
				guess_counter += 1
				lives -= 1
				print("Nope, try again.")
			guess_tracker.append(guess)
			print(guess_tracker)
		elif len(guess) > 1:
			print("Guess One Letter At A Time.")
			continue
		elif len(guess) == 'exit':
			exit()

	# play again prompt
	play_again = input("Play again?\n>").title()

	if play_again in ['Y', 'Yes', 'Yep', 'Yeppers', 'Yarp', 'again']:
		# reset game
		# select random word for game
		game_word = random.choice(word_list)
		hidden_word = len(game_word) * "_"
		letter_count = len(game_word)
		# set initial score
		score = 0
		# set initial guess and lives count
		guess_counter = 0
		lives = 7
		# create list to hold guessed values
		guess_tracker = []
		# start over
		splash_screen()
		pass
	elif play_again in ['No', 'N', 'Nope', 'Narp', 'Not', 'not now']:
		exit()
	else:
		print("Dummy.")
		exit()


splash_screen()

"""
https://www.geeksforgeeks.org/python-replace-to-k-at-ith-index-in-string/#


To Do
- add hint after 4th incorrect guess
	- show one letter of the word, subtract points
- difficulty level selector at start of game
	- Easy 		(10 lives)
 	- Medium	(7 lives)
  	- Hard		(4 lives)

- create tkinter GUI
	- Game Board
	- Lives
	- Guess counter
	- Secret word
	- Letter Tracker
	- Guess input

"""
