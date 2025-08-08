import numpy as np
import gymnasium as gym

BID_ACTION_OFFSET = 0
BID_ACTION_LEN = 6
CHOOSE_TROMF_ACTION_OFFSET = BID_ACTION_OFFSET + BID_ACTION_LEN

MAX_HAND_SIZE = 8

class CruceEnv(gym.Env):
    def __init__(self):
        # Define Hungarian card suits and ranks
        self.suits = ["roșu", "dubă", "verde", "ghindă"]
        self.ranks = ["II", "III", "IV", "IX", "X", "as"]
        self.bids = [33*i for i in range(1, BID_ACTION_LEN+1)]

        self.cards_in_hand = []

        # Call super init for gym.Env
        super().__init__()
        
    def _get_legal_actions(self):
        if self.phase == "licitație":
            legal = [0]  # pass is always legal
            for bid_id, bid_value in enumerate(self.bids, start=1):
                if bid_value > self.current_highest_bid:
                    legal.append(bid_id)
            legal = [i+BID_ACTION_OFFSET for i in legal]
            return legal
        elif self.phase == "alegere tromf":
            legal = [i for i in range(4)]
            legal = [i+CHOOSE_TROMF_ACTION_OFFSET for i in range(4)]
            return legal
        elif self.phase == "joc":
            legal = []
            


env = CruceEnv()
print(env.bids)