
# Simple Rule-Based Chatbot using Python

def chatbot():
    print("================================")
    print("       Welcome to ChatBot")
    print("================================")
    print("Chatbot: Hello! How can I help you?")
    print("Chatbot: Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["hello", "hi", "hey"]:
            print("Chatbot: Hello! Nice to meet you.")

        elif "how are you" in user_input:
            print("Chatbot: I am doing great. Thank you!")

        elif "your name" in user_input:
            print("Chatbot: I am a simple Python chatbot.")

        elif "help" in user_input:
            print("Chatbot: Sure! I am here to help you.")

        elif "time" in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print("Chatbot: Current time is", current_time)

        elif "thank" in user_input:
            print("Chatbot: You are welcome!")

        elif user_input in ["bye", "exit", "quit"]:
            print("Chatbot: Goodbye! Have a nice day.")
            break

        else:
            print("Chatbot: Sorry, I did not understand. Please try again.")


if __name__ == "__main__":
    chatbot()
