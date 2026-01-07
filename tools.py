from typing import Literal
import random
from state import GameState

VALID_MOVES = {"rock", "paper", "scissors", "bomb"}

def validate_move(move: str, used_bomb: bool) -> bool:
    if move not in VALID_MOVES:
        return False
    if move == "bomb" and used_bomb:
        return False
    return True

def resolve_round(user_move: str, bot_move: str) -> Literal["user", "bot", "draw"]:
    if user_move == bot_move:
        return "draw"
    if user_move == "bomb":
        return "user"
    if bot_move == "bomb":
        return "bot"

    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    return "user" if rules[user_move] == bot_move else "bot"

def update_game_state(state: GameState, winner: str):
    if winner == "user":
        state.user_score += 1
    elif winner == "bot":
        state.bot_score += 1

    state.round += 1
    if state.round > state.max_rounds:
        state.game_over = True

def bot_choose_move(state: GameState) -> str:
    moves = ["rock", "paper", "scissors"]
    if not state.bot_used_bomb:
        moves.append("bomb")
    choice = random.choice(moves)
    if choice == "bomb":
        state.bot_used_bomb = True
    return choice
