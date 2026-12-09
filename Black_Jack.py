def value_of_card(card):
    if card == "A":
        return 1
    elif card == "J":
        return 10
    elif card == "Q":
        return 10
    elif card == "K":
        return 10
    elif card == "2":
        return 2
    elif card == "3":
        return 3
    elif card == "4":
        return 4
    elif card == "5":
        return 5
    elif card == "6":
        return 6
    elif card == "7":
        return 7
    elif card == "8":
        return 8
    elif card == "9":
        return 9
    elif card == "10":
            return 10

# print(value_of_card("10"))

# def higher_card(card_one, card_two):
#     value_one = 10 if card_one in ("J", "Q", "K") else int(card_one) if card_one != "A" else 1
#     value_two = 10 if card_two in ("J", "Q", "K") else int(card_two) if card_two != "A" else 1

#     if value_one > value_two:
#         return card_one
#     elif value_two > value_one:
#         return card_two
#     else:
#         return card_one, card_two

def higher_card(card_one, card_two):
    facecards = ("J", "Q", "K")

    if card_one in facecards:
        value_one = 10
    elif card_one == "A":
        value_one = 1
    else:
        value_one = int(card_one)

    if card_two in facecards:
        value_two = 10
    elif card_two == "A":
        value_two = 1
    else:
        value_two = int(card_two)

    if value_one > value_two:
        return card_one
    elif value_two > value_one:
        return card_two
    else:
        return card_one, card_two
    
# print(higher_card("Q", "K"))

def value_of_ace(card_one, card_two):
    facecards = ("J", "Q", "K")

    if card_one in facecards:
        value_one = 10
    elif card_one == "A":
        value_one = 11
    else:
        value_one = int(card_one)

    if card_two in facecards:
        value_two = 10
    elif card_two == "A":
        value_two = 11
    else:
        value_two = int(card_two)

    total = value_one + value_two

    if total >= 11:
        ace = 1
    else:
        ace = 11
    return ace

# print (value_of_ace("7", "A"))


def isblackjack(card_one, card_two):
    facecards = ("J", "Q", "K")

    if card_one in facecards:
        value_one = 10
    elif card_one == "A":
        value_one = 11
    else:
        value_one = int(card_one)

    if card_two in facecards:
        value_two = 10
    elif card_two == "A":
        value_two = 11
    else:
        value_two = int(card_two)

    total = value_one + value_two

    blackjack = True if total == 21 else False

    return blackjack

# print (isblackjack("10", "9"))

def can_split_pairs(card_one, card_two):
    facecards = ("J", "Q", "K")

    if card_one in facecards:
        value_one = 10
    elif card_one == "A":
        value_one = 11
    else:
        value_one = int(card_one)

    if card_two in facecards:
        value_two = 10
    elif card_two == "A":
        value_two = 11
    else:
        value_two = int(card_two)

    if value_one == value_two:
        return True
    return False

# print (can_split_pairs("10", "A"))

def can_double_down(card_one, card_two):
    facecards = ("J", "Q", "K")

    if card_one in facecards:
        value_one = 10
    elif card_one == "A":
        value_one = 1
    else:
        value_one = int(card_one)

    if card_two in facecards:
        value_two = 10
    elif card_two == "A":
        value_two = 1
    else:
        value_two = int(card_two)

    if value_one + value_two == 9:
        return True
    elif value_one + value_two == 10:
        return True
    elif value_one + value_two == 11:
        return True
    else:
        return False

print (can_double_down("10", "2"))