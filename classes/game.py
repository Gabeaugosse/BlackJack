import numpy as np
import utils

from .player import Player


class Game():
    def __init__(self, num_players : int, deck : list):
        self.num_players = num_players
        self.deck = deck

        self.dealer = Player(np.inf, 10)
        self.players = [Player(5000,10) for _ in range(num_players)]
    
    def deal_cards(self) -> None:
        for player in (self.players + [self.dealer])*2 :
            player.add_card(self.deck.pop(0))

    def players_turn(self) -> None :
        dealer_card = self.dealer.get_hand()[0]

        for player in self.players :
            player_turn = True
            while player_turn :
                action = player.play(dealer_card=dealer_card, role='player')
                if action == 'Hit' :
                    player.add_card(self.deck.pop(0))
                elif action == 'Stand' :
                    player_turn = False
                elif action == 'Double' :
                    player.add_card(self.deck.pop(0))
                    player_turn = False
        
    def dealer_turn(self) -> None :
        dealer_turn = True
        while dealer_turn :
            action = self.dealer.play(dealer_card=self.dealer.get_hand()[0], role='dealer')
            if action == 'Hit' :
                    self.dealer.add_card(self.deck.pop(0))
            elif action == 'Stand' :
                    dealer_turn = False
    
    def make_results(self) -> list :
        results = []
        value_dealer = utils.value_hand(self.dealer.get_hand())

        for player in self.players :
            value_hand = utils.value_hand(player.get_hand())

            if value_hand > 21 :
                results.append('L')
            elif (value_dealer > 21) or (value_hand > value_dealer) :
                results.append('W')
            elif value_hand == value_dealer :
                results.append('D')
            elif value_hand < value_dealer :
                results.append('L')
        
        return results
    
    
    
    
    
    def show_hands(self) -> None:
        print('Players Hands :\n')
        for i,player in enumerate(self.players) :
            hand = player.get_hand()
            print(f'Player {i+1}',hand)
        print()
        print('Dealer Hand :',self.dealer.get_hand())
