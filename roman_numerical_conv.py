### Libraries ###
import math


### Constants ###
ROMAN_VALUES = {
    "I": 1,
    "V": 5, 
    "X": 10, 
    "L": 50,
    "C": 100, 
    "D": 500, 
    "M": 1000,
}


### Functions/Methods ###
def get_operation(): # For the way of convertion.
    while True:
        try:
            print("[SYSTEM] 1: Integer to Roman - 2: Roman to Integer")
            operation = int(input("[INPUT] Selection: "))
            if operation in [1, 2]:
                return operation
            else:
                print("[ERROR] Invalid input - enter 1 or 2.")
        except ValueError:
            print("[ERROR] Invalid value input - enter a number 1 or 2.")


def get_num(operation):
    if operation == 1: # Integer to Roman.
        while True:
            try:
                input_num = int(input("[INPUT] Enter your interger (1-3999): "))
                if 1 <= input_num <= 3999:
                    return input_num
                else:
                    print("[ERROR] Invalid input - the number must be between 1 and 3999.")
            except ValueError:
                print("[ERROR] Invalid value input - enter a valid integer.")
    else: # Roman to Integer - will be 2 - Needs to check for invalid sequences.
        while True:
            try:
                input_num = input("[INPUT] Enter your Roman numeral: ")
                if all(char in ROMAN_VALUES for char in input_num):
                    return input_num
                else:
                    print("[ERROR] Invalid input - enter a valid Roman numeral.")
            except ValueError:
                print("[ERROR] Invalid value input - enter a valid Roman numeral.")

def int_to_roman_conv(num):
    romans_dict = {v: k for k, v in ROMAN_VALUES.items() } # Reversing the dictionary.
    div = 10 ** math.floor(math.log10(num))
    
    roman_numeral = ""
    while num:
        last_digit = int(num / div)
        if last_digit <= 3:
            roman_numeral += romans_dict[div] * last_digit
        elif last_digit == 4:
            roman_numeral += romans_dict[div] + romans_dict[div * 5]
        elif 5 <= last_digit <= 8:
            roman_numeral += romans_dict[div * 5] + romans_dict[div] * (last_digit - 5 )
        elif last_digit == 9:
            roman_numeral += romans_dict[div] + romans_dict[div * 10]
        num -= last_digit * div
        div /= 10
    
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


### Core ###
def main():
    operation = get_operation()
    num = get_num(operation)
    
    if operation == 1:
        roman_numeral = int_to_roman_conv(num)
        print(f"[OUTPUT] The Roman numeral for {num} is {roman_numeral}")
    else:
        integer_value = roman_to_int_conv(num)
        print(f"[OUTPUT] The interger value for {num} is {integer_value}")


### Execute the Program ###
if __name__ == "__main__":
    main()


""" Notes
• Roman numerals are represented by diffrent symbols: I (1), V(5), X(10), L(50), C(100), D(500) and M(1000) - Additive principle.
• Symbols are placed from left to right based on the value, when a symbol of smaller value is placed before one of greater valie, 
the smaller value is subtracted from the greater one - Subtractive principle (e.g. IV = 4 or IX = 9).
• The same symbol cannot be used moree than three times in a row.
• The symbols V, L and D cannot be repeated.
• We can't have more than one smaller value before a greater value (e.g. IIX is not valid for 8, but VIII is).
• Numbers like XIVI are not valid.
• MMMCMXCIX (3999) is the largest number that can be created from the Roman numerals.
"""
