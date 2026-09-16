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

# Ordered from the largest to the smallest, including the subtractive pairs (CM, CD, XC, XL, IX, IV).
ROMAN_TABLE = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"),
    (1, "I"),
]

MIN_VALUE = 1
MAX_VALUE = 3999


### Functions/Methods ###
def int_to_roman_conv(num): # Greedy - take the biggest symbol that still fits, repeat.
    roman_numeral = ""
    for value, symbol in ROMAN_TABLE:
        count, num = divmod(num, value)
        roman_numeral += symbol * count

    return roman_numeral


def roman_to_int_conv(numeral): # A smaller value before a greater one is subtracted (subtractive principle).
    result = 0
    for i in range(len(numeral)):
        current_value = ROMAN_VALUES[numeral[i]]
        next_value = ROMAN_VALUES[numeral[i + 1]] if i + 1 < len(numeral) else 0
        if current_value < next_value:
            result -= current_value
        else:
            result += current_value

    return result


def is_valid_roman(numeral): # Round trip check - only the canonical spelling of a number survives it.
    if not numeral:
        return False
    if not all(char in ROMAN_VALUES for char in numeral):
        return False

    value = roman_to_int_conv(numeral)
    if not MIN_VALUE <= value <= MAX_VALUE:
        return False

    return int_to_roman_conv(value) == numeral # Rejects IIII, IIX, VV, XIVI etc.


def get_operation(): # For the way of conversion.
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


def get_integer(): # Integer to Roman.
    while True:
        try:
            input_num = int(input(f"[INPUT] Enter your integer ({MIN_VALUE}-{MAX_VALUE}): "))
            if MIN_VALUE <= input_num <= MAX_VALUE:
                return input_num
            else:
                print(f"[ERROR] Invalid input - the number must be between {MIN_VALUE} and {MAX_VALUE}.")
        except ValueError:
            print("[ERROR] Invalid value input - enter a valid integer.")


def get_roman(): # Roman to Integer - the sequence itself has to be a valid one.
    while True:
        input_numeral = input("[INPUT] Enter your Roman numeral: ").strip().upper()
        if is_valid_roman(input_numeral):
            return input_numeral
        else:
            print("[ERROR] Invalid input - enter a valid Roman numeral (I, V, X, L, C, D, M).")


### Core ###
def main():
    operation = get_operation()

    if operation == 1:
        num = get_integer()
        roman_numeral = int_to_roman_conv(num)
        print(f"[OUTPUT] The Roman numeral for {num} is {roman_numeral}")
    else:
        numeral = get_roman()
        integer_value = roman_to_int_conv(numeral)
        print(f"[OUTPUT] The integer value for {numeral} is {integer_value}")


### Execute the Program ###
if __name__ == "__main__":
    main()


""" Notes
• Roman numerals are represented by different symbols: I (1), V (5), X (10), L (50), C (100), D (500) and M (1000) - Additive principle.
• Symbols are placed from left to right based on the value, when a symbol of smaller value is placed before one of greater value,
the smaller value is subtracted from the greater one - Subtractive principle (e.g. IV = 4 or IX = 9).
• The same symbol cannot be used more than three times in a row.
• The symbols V, L and D cannot be repeated.
• We can't have more than one smaller value before a greater value (e.g. IIX is not valid for 8, but VIII is).
• Numbers like XIVI are not valid.
• MMMCMXCIX (3999) is the largest number that can be created from the Roman numerals.

Changes from roman_numerical_conv.py:
• int_to_roman_conv - dropped math.log10 and the digit by digit branching. The old version divided its
divisor with / so it turned into a float (10.0, 1.0) and looked symbols up with it, and the 9 case read
romans_dict[div * 10] which has no key once div is 1000. ROMAN_TABLE with the subtractive pairs baked in
removes both.
• is_valid_roman - the old get_num only checked that every character was a Roman symbol, so IIII, IIX, VV
and XIVI were all accepted. Converting to an integer and back and comparing the two spellings only lets the
canonical one through, which covers every rule in the notes above at once.
• Empty input used to pass the all() check (it is vacuously true) and print 0 - now rejected.
• Roman input is stripped and upper cased, so "mcmxciv" works.
• get_num split into get_integer and get_roman - the operation was being passed in just to pick a branch,
and the Roman branch was wrapped in a try/except ValueError that input() can never raise.
• Typos fixed: interger, convertion, diffrent, valie, moree.
"""
