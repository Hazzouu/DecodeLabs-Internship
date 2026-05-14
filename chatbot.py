knowledge_base = {
    "hello": "Hi there! How can I help you today?",
    "status": "All systems are currently running smoothly.",
    "help": "Sure, I can assist you. What do you need help with?",
    "weather": "I am a simple bot and cannot check the weather, but I hope it's nice outside!",
    "time": "I don't have a clock, but time flies when you're having fun!"
}

while True:
    user_input = input("You: ")
    sanitized_input = user_input.strip().lower()

    if sanitized_input in ['exit', 'quit']:
        print("Bot: Goodbye! Have a great day.")
        break
    elif sanitized_input == 'help':
        print(f"Bot: {knowledge_base['help']}")
        follow_up_input = input("Bot: Are you looking for technical support or account assistance?\nYou: ")
        sanitized_follow_up = follow_up_input.strip().lower()
        if sanitized_follow_up == 'technical':
            print("Bot: Connecting you to our technical support team...")
        else:
            print("Bot: Directing you to account assistance resources...")
    else:
        response = knowledge_base.get(sanitized_input, "I do not understand.")
        print(f"Bot: {response}")
