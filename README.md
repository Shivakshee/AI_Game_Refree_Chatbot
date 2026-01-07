# AI Game Referee — Rock–Paper–Scissors–Plus

## Overview

This project implements a conversational AI referee for a modified Rock–Paper–Scissors game ("Rock–Paper–Scissors–Plus").

The system is designed using an agent + tools architecture inspired by Google ADK, with explicit state management across multiple conversational turns.

The referee enforces game rules, tracks state across rounds, and produces human-readable explanations for each decision.

## Game Rules

- The game is played over 3 rounds (best of 3).
- Allowed moves: rock, paper, scissors, bomb.
- Each player may use bomb only once per game.
- Bomb defeats any other move.
- Bomb vs bomb results in a draw.
- Invalid input wastes the round.
- The game automatically ends after 3 rounds and declares a final result.

## Architecture & Design

### Agent-Tool Separation

The system is structured around three clear layers:

**Agent (Referee)**
- Manages conversation flow
- Decides when to invoke tools
- Produces natural-language responses

**Tools**
- `interpret_user_action` – validates and normalizes user input
- `adjudicate_turn` – determines round outcome based on rules
- `commit_turn_outcome` – mutates game state safely and explicitly

**State**
- Game state is stored in a dedicated GameState object
- No game data is stored implicitly in prompts or text
- State persists across turns and is mutated only via tools

This separation mirrors real-world conversational agent systems and avoids prompt-only memory.

### State Model

The game state tracks:
- Current round number
- Scores for user and bot
- Remaining power moves (bomb usage)
- History of completed rounds
- Game completion flag

This design ensures deterministic behavior, transparency, and easy extensibility.

### Bot Strategy

The bot uses a simple but intentional strategy:
- Avoids using bomb early in the game
- Uses bomb only when losing in later rounds
- Otherwise selects standard moves

This prevents purely random behavior and makes the referee's decisions easier to explain and evaluate.

## Interface

The game runs as a terminal-based conversational agent.

This choice keeps the focus on:
- Multi-turn state management
- Rule enforcement
- Agent behavior and tool usage

No UI or deployment infrastructure is required to evaluate the system.

## How to Run

```bash
python main.py
```

Follow the on-screen instructions to play through the game.


## Summary

This project demonstrates:
- Stateful conversational agent design
- Explicit tool-based rule enforcement
- Clear separation of concerns
- Practical application of ADK-style architecture

The focus is on correctness, clarity, and explainability rather than UI complexity.