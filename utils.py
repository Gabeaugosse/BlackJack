from const import *

def flat(lst : list) -> list :
    """Takes a 2D list in input and flatten it

    Args:
        lst (list): 2D List meaning nested list

    Returns:
        list: Flattened initial list
    """
    return  [element for sub_liste in lst for element in sub_liste]

def value_hand(hand : list) -> list :
    value = sum(11 if carte[:-1] == 'A' else DECK_VALUES[carte[:-1]] for carte in hand)
    num_aces = hand.count('A')
    while value > 21 and num_aces > 0:
        value -= 10
        nombre_as -= 1
    return value