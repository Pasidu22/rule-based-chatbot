# chatbot.py

def chatbot_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "bye" in user_input:
        return "Goodbye! Have a nice day!"
    elif "thanks" in user_input or "thank you" in user_input:
        return "You're welcome!"
    else:
        return "I'm not sure I understand. Can you rephrase?"

if __name__ == "__main__":
    print("Chatbot: Hi! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "bye":
            print("Chatbot: Goodbye!")
            break
        print("Chatbot:", chatbot_response(user_input))
