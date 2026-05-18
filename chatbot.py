import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()
history = []

print("="*50)
print("  Chatbot CLI - Powered by Claude")
print("  Ketik 'exit' untuk keluar")
print("  Ketik 'clear' untuk reset percakapan")
print("="*50)
print()

while True:
    user_input = input("Kamu: ").strip()

    if not user_input:
        continue
    if user_input.lower() == 'exit':
        print("Sampai jumpa!")
        break
    if user_input.lower() == 'clear':
        history = []
        print("Percakapan direset.\n")
        continue

    history.append({"role": "user", "content": user_input})

    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1024,
        system="Kamu adalah asisten yang helpful. Jawab dalam Bahasa Indonesia.",
        messages=history
    )

    reply = response.content[0].text
    history.append({"role": "assistant", "content": reply})

    print(f"\nClaude: {reply}\n")
