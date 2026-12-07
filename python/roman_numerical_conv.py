### Libraries/Packages ###
import os
import sys


### Constants ###
## Roman numeral values as individual symbols ##
ROMAN_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

## Sorted from the largest to the smallest, subtractive pairs included (CM, CD, XC etc.) ##
ROMAN_TABLE = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"),
    (1, "I"),
]

MIN_VALUE = 1
MAX_VALUE = 3999 # Anything above this is not representable in Roman numerals.


### Functions/Methods ###
def get_operation(): # For the way of conversion.
    while True:
        try:
            print("[SYSTEM] 1: Integer to Roman - 2: Roman to Integer")
            operation = int(input("[INPUT] Your selection: "))
            if operation in [1, 2]:
                return operation
            else:
                print("[ERROR] Invalid user input - enter 1 or 2.")
        except ValueError:
            print("[ERROR] Invalid value input - enter a number 1 or 2.")


def get_int(): # Integer to Roman.
    while True:
        try:
            input_num = int(input(f"[INPUT] Enter your integer {MIN_VALUE}-{MAX_VALUE}: "))
            if MIN_VALUE <= input_num <= MAX_VALUE:
                return input_num
            else:
                print(f"[ERROR] Invalid user input - the number must be between {MIN_VALUE} and {MAX_VALUE}.")
        except ValueError:
            print("[ERROR] Invalid value input - enter a valid integer.")


def get_roman(): # Roman to Integer.
    while True:
        input_numeral = input("[INPUT] Enter your Roman numeral: ").strip().upper()
        if is_valid_roman(input_numeral):
            return input_numeral
        else:
            print("[ERROR] Invalid input - enter a valid Roman numeral (I, V, X, L, C, D, M).")


def int_to_roman_conv(num):
    roman_numeral = ""
    for value, symbol in ROMAN_TABLE:
        count, num = divmod(num, value)
        roman_numeral += symbol * count

    return roman_numeral


def roman_to_int_conv(num):
    result = 0
    for i in range(len(num)):
        current_value = ROMAN_VALUES[num[i]]
        next_value = ROMAN_VALUES[num[i + 1]] if i + 1 < len(num) else 0
        if current_value < next_value:
            result -= current_value
        else:
            result += current_value

    return result


def is_valid_roman(numeral): # Check if the Roman numeral has canonical spelling.
    if not numeral:
        return False
    if not all(char in ROMAN_VALUES for char in numeral):
        return False

    value = roman_to_int_conv(numeral)
    if not MIN_VALUE <= value <= MAX_VALUE:
        return False

    return int_to_roman_conv(value) == numeral # Rejects IIII, IIX, VV, XIVI etc.


### Core ###
def main():
    operation = get_operation()

    if operation == 1:
        num = get_int()
        roman_numeral = int_to_roman_conv(num)
        print(f"[OUTPUT] The Roman numeral for {num} is {roman_numeral}")
    else:
        numeral = get_roman()
        integer_value = roman_to_int_conv(numeral)
        print(f"[OUTPUT] The integer value for {numeral} is {integer_value}")


### Execution ###
if __name__ == "__main__":
    main()


""" 
~ Notes ~
• Roman numerals are represented by different symbols: I (1), V(5), X(10), L(50), C(100), D(500) and M(1000) - Additive principle.
• Symbols are placed from left to right based on the value, when a symbol of smaller value is placed before one of greater value, 
the smaller value is subtracted from the greater one - Subtractive principle (e.g. IV = 4 or IX = 9).
• The same symbol cannot be used more than three times in a row.
• The symbols V, L and D cannot be repeated.
• We can't have more than one smaller value before a greater value (e.g. IIX is not valid for 8, but VIII is).
• Numbers like XIVI are not valid.
• MMMCMXCIX (3999) is the largest number that can be created from the Roman numerals.
"""
