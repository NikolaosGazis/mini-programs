### Functions/Methods ###
def get_card_number():
    while True:
        number = input("[SYSTEM] Enter your Credit Card #: ")
        number = number.replace("-", "").replace(" ", "")

        if number.isnumeric() and 13 <= len(number) <= 19:
            break
        else:
            print("[SYSTEM] You have not entered a valid input for a Credit Card number.")

    number = number[::-1]
    return number


def odd_sum(card_number):
    total = 0
    for i in card_number[0::2]:
        total += int(i)
    return total


def double_digits(card_number):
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
        print("[SYSTEM] The Credit Card number you have entered is Valid!")
    else:
        print("[ERROR] The Credit Card number you have entered is not-valid!")


### Core ###
def main():
    card_number = get_card_number()
    odd_total = odd_sum(card_number)
    even_total = double_digits(card_number)
    validation(odd_total, even_total)


### Execute the Program ###
if __name__ == "__main__":
    main()


""" Notes
- To validate if a Credit Card number is valid, the following requirements must be met:
• Add all odd-place digits from right to left.
• Double every second digit from right to left, then sum the numbers.
• If the summed number is divided by 10, then the Card is valid.
"""
