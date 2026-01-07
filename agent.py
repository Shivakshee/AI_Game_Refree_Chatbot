from state import GameState
from tools import validate_move, resolve_round, update_game_state, bot_choose_move

class GameAgent:
    def __init__(self):
        self.state = GameState()

    def explain_rules(self):
        return (
            "Game Rules:\n"
            "1. Best of 3 rounds\n"
            "2. Moves: rock, paper, scissors, bomb\n"
            "3. Bomb can be used once\n"
            "4. Bomb beats everything\n"
            "5. Invalid move wastes the round"
        )

    def handle_turn(self, user_input: str) -> str:
        state = self.state

        if state.game_over:
            return "The game is already over."

        user_move = user_input.lower().strip()

        valid = validate_move(user_move, state.user_used_bomb)
        if not valid:
            update_game_state(state, "draw")
            return f"Round {state.round - 1}: Invalid move. Round wasted."

        if user_move == "bomb":
            state.user_used_bomb = True

        bot_move = bot_choose_move(state)
        winner = resolve_round(user_move, bot_move)

        update_game_state(state, winner)

        response = (
            f"Round {state.round - 1}\n"
            f"Your move: {user_move}\n"
            f"Bot move: {bot_move}\n"
            f"Winner: {winner}\n"
            f"Score → You: {state.user_score}, Bot: {state.bot_score}"
        )

        if state.game_over:
            response += "\n\nGame Over! "
            if state.user_score > state.bot_score:
                response += "You win!"
            elif state.user_score < state.bot_score:
                response += "Bot wins!"
            else:
                response += "It's a draw!"

        return response
