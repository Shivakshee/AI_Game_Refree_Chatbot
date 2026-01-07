from agent import GameAgent

def main():
    agent = GameAgent()
    print(agent.explain_rules())

    while not agent.state.game_over:
        user_input = input("\nEnter your move: ")
        output = agent.handle_turn(user_input)
        print(output)

if __name__ == "__main__":
    main()
