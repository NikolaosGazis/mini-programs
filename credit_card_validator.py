### Constants/Parameters ###
ODD_DIGIT_SUM = 0
EVEN_DIGIT_SUM = 0
TOTAL = 0


### Functions/Methods ###
def get_card_number():
    while True:
        number = input("[SYSTEM] Enter your Credit Card #: ")
        number = number.replace("-", "").replace(" ", "")
        
        if number.isnumeric() and 13 <= len(number) <= 19: # Card types (Visa, Mastercard, Amex) can have from 13 to 19 didgits.
            break
        else:
            print("[SYSTEM] You have not entered a valid input for a Credit Card number!")
    
    number = number[::-1]
    return number


def odd_sum(card_number, ODD_DIGIT_SUM): # Iterating from right to the left of the Odd digits in thecard number.
    for i in card_number[0::2]:
        ODD_DIGIT_SUM += int(i)
    
    return ODD_DIGIT_SUM


def double_digits(card_number, EVEN_DIGIT_SUM): # Iterating from right to the left of the Even digits in the card number, doubling them and adding them.
    for i in card_number[1::2]:
        i = int(i) * 2
        if i >= 10: # Split.
            EVEN_DIGIT_SUM += (1 + (i % 10))
        else:
            EVEN_DIGIT_SUM += i
    
    return EVEN_DIGIT_SUM


def validation(TOTAL, ODD_DIGIT_SUM, EVEN_DIGIT_SUM):
    TOTAL = ODD_DIGIT_SUM + EVEN_DIGIT_SUM
    
    if TOTAL % 10 == 0:
        print("[SYSTEM] The Credit Card number you have entered is valid!")
    else:
        print("[ERROR] The Credit Card number you have entered is NOT valid, try again!")


### Core ###
def main():
    card_number = get_card_number()
    
    ODD_DIGIT_SUM = odd_sum(card_number, ODD_DIGIT_SUM)
    EVEN_DIGIT_SUM = double_digits(card_number, EVEN_DIGIT_SUM)
    validation(TOTAL, ODD_DIGIT_SUM, EVEN_DIGIT_SUM)


### Execute the Program ###
if __name__ == "__main__":
    main()


""" 
~ Notes ~
• To validate if a Credit Card number is valid, the following requirements must be met:
• Add all odd-place digits from right to left.
• Double every second digit from right to left, then sum the numbers.
• If the summed number is divided by 10, then the Card is valid.
"""
