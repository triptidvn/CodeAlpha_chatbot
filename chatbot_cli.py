"""Chat with the FAQ bot right in your terminal. Run: python chatbot_cli.py"""

from matcher import FAQMatcher


def main():
    print("FAQ Bot: Hey! Ask me anything about orders, shipping, returns, payments, or your account.")
    print("FAQ Bot: (type 'quit' whenever you want to leave)\n")

    matcher = FAQMatcher()

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit", "bye"}:
            print("FAQ Bot: Goodbye! Have a great day.")
            break

        answer, score, matched_question = matcher.get_response(user_input)
        print(f"FAQ Bot: {answer}")
        if matched_question:
            print(f'          (matched: "{matched_question}", confidence: {score:.2f})')
        print()


if __name__ == "__main__":
    main()
