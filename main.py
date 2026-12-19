from app.agent import build_graph


def main() -> None:
    graph = build_graph()

    state = {
        "messages": [],
        "intent": "",
        "name": "",
        "email": "",
        "platform": "",
        "stage": "",
    }

    print("AutoStream AI Agent (type 'exit' or 'quit' to quit)\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBot: Goodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in {"exit", "quit"}:
            print("Bot: Goodbye!")
            break

        # If in lead collection, treat input as the next missing slot value
        if state.get("stage") == "lead_collection":
            if not state.get("name"):
                state["name"] = user_input
            elif not state.get("email"):
                state["email"] = user_input
            elif not state.get("platform"):
                state["platform"] = user_input
        else:
            state["messages"].append(user_input)

        # Run agent safely
        try:
            state = graph.invoke(state)
        except Exception as exc:
            print(f"Bot: Something went wrong while processing your request: {exc}")
            continue

        if state.get("messages"):
            print("Bot:", state["messages"][-1])


if __name__ == "__main__":
    main()