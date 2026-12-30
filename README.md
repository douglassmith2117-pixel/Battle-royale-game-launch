# BATTLE ROYAL GAME LAUNCH ⚔

## Overview

A command line in python application that simulates a game launch interface.Users can select between battle royale and Practice modes and provide the required information and receive appropriate launch messages.(Explain the overall idea in easier terms)

## Features

- Welcomes the user to the game
- Program asks the user to select a gamemode
- program asks for even more selections based on the type of gamemode selected(and prints an error message if theres been an incorrect input)
- User gets appropriate output messages onces every prefrence has been selected to begin the game


## Tech stack

- Language:Python 3.14
- Editor:Visual studio code
- (No libraries or modules used)


## Installation/Setup

### Prerequisites
- Python 3 installed

### Running the project
1.Download or clone the repository
2.Navigate to the project directory
3.Run the Following command:

'''bash
python"main.py"

## Usage

 (Learn what it means by installing a project from github and run it on your device and edit this nicely)

- The program first welcome you and then ask you to select a gamemode you prefer(note that selection is only one at a time)
- If you selected Br(battel royale), the program will ask for you to give the number of players that are currently present in your lobby ,after that it prints the appropriate messages which is how many players its finding to make a full squad and initializing the game
- If you selected practice, the program will then ask you to select for a map that you prefere to train in and then it prints out the approriate message noting the game is initializing at the same time.
(![alt text](<Screenshot 2026-12-12 090105-1.png>))

## Project structure

- main.py
- README.md

## Development process

This program began only as a bunch of functions that just displays necessary output(Which was simple), then began adding small details to the program that make it a bit more complex but 
run the way it is supposed to with much for functionality, with its general idea though of on paper.
- The main loop validates the selected game mode
- The Battle Royale loop validates the selected gamemode
- The Practice loop validates the selected map
One of the functions has its statment in a while loop that displays output according to the users input of the number of teamaates in the lobby and only repeats if the user inputs and invalid number of squad members.


## Lessons Learned

During the development , I learned:

- How control flows throught a program ,espacially one with loops ,statements and functions
- A function that is only defined but not called that has user input(due to the ' input()' function )wiil only request that input if the function was called,not when its defined.
- When declaring a global variable, declare first(with the variables name only ,dont declare and define it in the same line) then assign the value you want in the next line with the variable name you declared in the line before.
- Functions can be defined first even with variables with no objects in them but for so long as those variables will be assigned later in the program.
- Of course you can define a function first (rather than begining with the variable)but make sure to make a variable before you call the function, otherwise you will run into a Nameerror. 
- Indent each block properly to where it needs to be by 4 spaces (though some books say 5)
- Dont be afraid in transforming a simple exercise into a coplex program that has functionality,give your self a chance to guenuinly challenge yourself and try to combine a majority of what you learned even in just one program.
- The global keyword tells python that the variable is in the global scope module.
I had a sort of delight and satisfaction in making this program(yes thats a mature way of saying i had fun) and to be honest, this is so far the biggest project
that has several concepts ive learned (and the fact that i made it independently)


## Areas for improvement:

- Add more gamemodes and a number of players that suits that gamemode
- Add a Try and except block to handle errors
- Add more maps 
- Update the variable gameplay options to gamemode 
- Have the user insert a name