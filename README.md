# Basic Rule-Based Chatbot

A simple Python chatbot that responds to predefined user inputs like greetings and farewells. Built to demonstrate core Python concepts: `if-elif` statements, functions, loops, and input/output.

## Features

- Responds to common conversational inputs:
  - `hello`, `hi`, `hey` → "Hi!"
  - `how are you` → "I'm fine, thanks! How about you?"
  - `bye`, `goodbye`, `see you` → "Goodbye! Have a great day!"
  - `what is your name`, `who are you` → "I'm a simple rule-based chatbot."
- Falls back gracefully to a default message for unrecognized input.
- Runs in a loop until the user says goodbye.

## Key Concepts Used

- `if-elif` conditional logic
- Functions
- Loops (`while`)
- Input/output handling

## Requirements

- Python 3.x (no external libraries needed)

## How to Run

```bash
python chatbot.py
```

Then start chatting in your terminal. Type `bye`, `goodbye`, or `see you` to exit.

## Example

```
Chatbot: Hello! Type 'bye' anytime to exit.
You: hello
Chatbot: Hi!
You: how are you
Chatbot: I'm fine, thanks! How about you?
You: bye
Chatbot: Goodbye! Have a great day!
```

## Possible Improvements

- Add more predefined responses and keywords.
- Use regex or fuzzy matching for more flexible input handling.
- Integrate with an NLP library (e.g., NLTK, spaCy) for smarter responses.
- Build a GUI or web interface using Tkinter, Flask, or Streamlit.

## License

Free to use and modify for learning purposes.
