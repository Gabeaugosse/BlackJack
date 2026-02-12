import random

from classes.game import Game
from const import *
from utils import *


def main():
    num_simulation = 1000000
    num_players = 4

    final_results = {'W' : 0,
                     'D' : 0,
                     'L' : 0}
    
    for _ in range(num_simulation) :
        # Create the deck (modify const file if needed)
        cards = random.sample(flat([[card + color for color in DECK_COLORS]*NUM_DECKS for card in DECK_CARDS]), len(DECK_COLORS)*len(DECK_CARDS)*NUM_DECKS)
        
        # Put the red card in it : random number between 50% and 70% of deck length
        cards = cards[:int(len(cards)*random.uniform(0.5, 0.7))]
        
        game = Game(num_players=num_players, deck=cards)

        game.deal_cards()

        game.players_turn()

        game.dealer_turn()

        results = game.make_results()
        
        final_results['W'] += results.count('W')
        final_results['D'] += results.count('D')
        final_results['L'] += results.count('L')
    print(final_results)
    
    for key, val in final_results.items() :
        print(key, round(100*val/(num_simulation*num_players)), '%')
    # game.show_hands()





    
    
if __name__ == "__main__" :
    main()