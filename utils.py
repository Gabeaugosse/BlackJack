def flat(lst : list) -> list :
    """Takes a 2D list in input and flatten it

    Args:
        lst (list): 2D List meaning nested list

    Returns:
        list: Flattened initial list
    """
    return  [element for sub_liste in lst for element in sub_liste]