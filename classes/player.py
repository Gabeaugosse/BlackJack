# Class for each player on the table, including the dealer 
import utils

class Player():
    def __init__(self, reserve : int, bet : int) -> None:
        """Initialization

        Args:
            reserve (int): How much money left the guy have (+ inf for the dealer)
            bet (int): How much money on  a particular hand
        """
        self.hand = []
        self.reserve = reserve
        self.bet = bet
    
    def add_card(self, card : str) -> None:
        """ Add a card to player hand 

        Args:
            card (str): card to be added
        """
        self.hand.append(card)
    
    def get_hand(self) -> list :
        """Get the hand for the player

        Returns:
            list: list of each card in the player hand
        """
        return self.hand
    
    def play(self, dealer_card : str, role : str) -> str :
        if role == 'player' :
            value_hand = utils.value_hand(self.hand)
            if value_hand >= 18 :
                return 'Stand'
            else :
                return 'Hit'
        
        elif role == 'dealer':
            value_hand = utils.value_hand(self.hand)
            if value_hand >= 17 :
                return 'Stand'
            else :
                return 'Hit'
    

