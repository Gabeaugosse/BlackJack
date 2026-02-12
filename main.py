import random

from classes.player import Player
from const import *
from utils import *


def main():
    # Create the deck (modify const file if needed)
    cards = random.sample(flat([[card + color for color in DECK_COLORS]*NUM_DECKS for card in DECK_CARDS]), len(DECK_COLORS)*len(DECK_CARDS)*NUM_DECKS)
    
    # Put the red card in it : random number between 50% and 70% of deck length
    cards = cards[:int(len(cards)*random.uniform(0.5, 0.7))]
    
    
if __name__ == "__main__" :
    main()