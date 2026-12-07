import os
from google import genai
from google.genai import types

os.environ["GEMINI_API_KEY"] = "paste_your_key_here"

API_KEY = os.environ.get("GEMINI_API_KEY")
if not API_KEY:
    raise SystemExit("API key not found. Set GEMINI_API_KEY first.")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"

config = types.GenerateContentConfig(
    system_instruction="You are a friendly chatbot",
    temperature=0.7,
)

history = []


def ask_llm(history):
    response = client.models.generate_content(
        model=MODEL,
        contents=history,
        config=config,
    )
    return response.text


print("Chatbot started. Type 'exit' to quit.")

while True:
    user_text = input("You: ").strip()
    if user_text.lower() == "exit":
        break
    if not user_text:
        continue

    history.append(types.Content(role="user", parts=[types.Part(text=user_text)]))
    reply = ask_llm(history)
    history.append(types.Content(role="model", parts=[types.Part(text=reply)]))

    print("Bot:", reply)