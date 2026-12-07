# Friendly Chatbot

A command-line chatbot built with Python and the Gemini API.
It remembers the conversation, so you can ask follow-up questions.

## Features
- Chat with a friendly assistant in the terminal
- Remembers earlier messages in the same chat
- Custom system instruction (the bot's role and personality)
- Adjustable temperature setting

## How to run
1. Install Python 3
2. Install the library:
   pip install -r requirements.txt
3. Get a free API key from Google AI Studio
4. In chatbot.py, replace paste_your_key_here with your key
5. Run the program:
   python chatbot.py
6. Type your question. Type exit to stop.

## What I learned
- LLMs don't remember anything by themselves, so the full chat history is sent with every request
- A system instruction controls how the bot behaves
- Temperature controls how creative or predictable the answers are

## Future improvements
- Voice input and output
- Save chat history to a file
- Error handling for network and quota errors
