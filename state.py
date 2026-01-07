class GameState:
    def __init__(self):
        self.round = 1
        self.max_rounds = 3
        self.user_score = 0
        self.bot_score = 0
        self.user_used_bomb = False
        self.bot_used_bomb = False
        self.game_over = False
