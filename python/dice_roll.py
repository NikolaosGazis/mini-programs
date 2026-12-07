### Libraries/Packages ###
import os
import sys
import random


### Constants ###
## ASCII Art of Dice ##
DICE_ART = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘",
    ),
    2: (
        "┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘",
    ),
    3: (
        "┌─────────┐",
        "│  ●      │",
        "│    ●    │",
        "│      ●  │",
        "└─────────┘",
    ),
    4: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    5: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    6: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
}


DIE_HEIGHT = len(DICE_ART[1]) # Number of rows in ASCII art for each die.
DIE_WIDTH = len(DICE_ART[1][0]) # Number of columns in ASCII art for each die.
DIE_FACE_SEPARATOR = " " # Space between each die printed.


### Functions/Methods ###
def get_dice_number(): # Ask user how many die/dice they want to roll.
    dice_input = input("[SYSTEM] How many dice do you want to roll? (1-6): ")
    while not dice_input.isdigit() or not (1 <= int(dice_input) <= 6):
        dice_input = input("[ERROR] Invalid input. Please enter a number between 1 and 6: ")

    return int(dice_input)


def roll_dice(num_dice): # Roll the dice and store them.
    print(f"[SYSTEM] Rolling {num_dice} dice...")
    dice = [] # List.

    for _ in range(num_dice):
        roll = random.randint(1, 6)
        dice.append(roll)

    print(f"[SYSTEM] Your rolls are: {dice}, a total of {sum(dice)}!")
    return dice


def display_dice(dice): # Draw the resulting dice in ASCII.
    dice_faces = []

    for die in dice: # For the total of dice rolled.
        dice_faces.append(DICE_ART[die])

    # Die face rows #
    dice_rows = []
    for row_idx in range(DIE_HEIGHT): # Go through each row of the die face.
        row_components = []
        for die in dice_faces:
            row_components.append(die[row_idx])
        row_string = DIE_FACE_SEPARATOR.join(row_components)
        dice_rows.append(row_string)

    # Header #
    width = len(dice_rows[0])
    diagram_header = " RESULTS  ".center(width, "~")

    dice_faces_diagram = "\n".join([diagram_header] + dice_rows)

    return dice_faces_diagram


### Core ###
def main():
    dice_input = get_dice_number()
    dice = roll_dice(dice_input)
    dice_face_diagram = display_dice(dice)

    print(f"{dice_face_diagram}")


### Execution ###
if __name__ == "__main__":
    main()


"""
~ Notes ~
• The die faces use box-drawing and ● characters, the terminal has to be UTF-8.
• On Windows cmd that means chcp 65001 first, otherwise printing raises UnicodeEncodeError.
"""
