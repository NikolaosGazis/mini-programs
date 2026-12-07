### Libraries/Packages ###
import os
import sys


### Constants ###
MIN_LENGTH = 13 # Card types (Visa, Mastercard, Amex) can have from 13 to 19 digits.
MAX_LENGTH = 19


### Functions/Methods ###
def get_card_number():
    while True:
        number = input("[SYSTEM] Enter your Credit Card #: ")
        number = number.replace("-", "").replace(" ", "")

        # isascii() as well, since isdigit() also accepts things like superscripts.
        if number.isascii() and number.isdigit() and MIN_LENGTH <= len(number) <= MAX_LENGTH:
            break
        else:
            print("[SYSTEM] You have not entered a valid input for a Credit Card number!")

    number = number[::-1]
    return number


def odd_sum(card_number): # Odd digits, counted from the right of the card number.
    total = 0
    for i in card_number[0::2]:
        total += int(i)

    return total


def double_digits(card_number): # Even digits from the right, doubled and then added.
    total = 0
    for i in card_number[1::2]:
        i = int(i) * 2

        if i >= 10: # Split.
            total += (1 + (i % 10))
        else:
            total += i

    return total


def validation(odd_digit_sum, even_digit_sum):
    total = odd_digit_sum + even_digit_sum

    if total % 10 == 0:
        print("[SYSTEM] The Credit Card number you have entered is valid!")
    else:
        print("[ERROR] The Credit Card number you have entered is NOT valid, try again!")

    return total % 10 == 0


### Core ###
def main():
    card_number = get_card_number()

    odd_digit_sum = odd_sum(card_number)
    even_digit_sum = double_digits(card_number)
    validation(odd_digit_sum, even_digit_sum)


### Execution ###
if __name__ == "__main__":
    main()


"""
~ Notes ~
• To validate if a Credit Card number is valid, the following requirements must be met:
• Add all odd-place digits from right to left.
• Double every second digit from right to left, then sum the numbers.
• If the summed number is divided by 10, then the Card is valid.
"""
