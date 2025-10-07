def chatbot_response(user_input):
    user_input = user_input.lower()

    # Greeting responses
    greetings = ["hello", "hi", "hey", "namaste"]
    if any(word in user_input for word in greetings):
        return "Hello! How can I help you today?"

    # Help-related
    elif "help" in user_input or "support" in user_input:
        return "Sure, I'm here to help! Please tell me what you need assistance with."

    # Name-related
    elif "your name" in user_input:
        return "I'm PyBot, your friendly chatbot!"

    # Weather-related (dummy response)
    elif "weather" in user_input:
        return "I'm not connected to live weather, but it's always sunny in Python land ☀️"

    # Bye
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day!"

    # Fallback
    else:
        return "I'm not sure I understand. Can you rephrase that?"

def main():
    print("🤖 PyBot: Hello! I'm your chatbot. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("🤖 PyBot: Goodbye! 👋")
            break

        response = chatbot_response(user_input)
        print(f"🤖 PyBot: {response}")

if __name__ == "__main__":
    main()
