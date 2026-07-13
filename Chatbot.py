"""
Basic Rule-Based Chatbot
-------------------------
A simple chatbot that replies to predefined user inputs
using if-elif statements, functions, and loops.
"""


def get_response(user_input):
    """Return a predefined reply based on the user's input."""
    text = user_input.lower().strip()

    if text in ("hello", "hi", "hey"):
        return "Hi!"
    elif text in ("how are you", "how are you?", "how r u"):
        return "I'm fine, thanks! How about you?"
    elif text in ("bye", "goodbye", "see you"):
        return "Goodbye! Have a great day!"
    elif text in ("what is your name", "who are you"):
        return "I'm a simple rule-based chatbot."
    elif text == "":
        return "Please say something!"
    else:
        return "Sorry, I didn't understand that. Can you rephrase?"


def chat():
    """Run the chatbot loop until the user says 'bye'."""
    print("Chatbot: Hello! Type 'bye' anytime to exit.")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Chatbot:", response)

        if user_input.lower().strip() in ("bye", "goodbye", "see you"):
            break


if __name__ == "__main__":
    chat()
