import random

responses = {
    "hi": ["Hello!", "Hi there!", "Hey!"],
    "how are you": ["I'm doing great!", "All good 😊"],
    "your name": ["I'm a simple chatbot."],
    "bye": ["Bye!", "Goodbye!"]
}

print("Chatbot started (type 'bye' to exit)")

while True:
    user_input = input("You: ").lower()

    if "bye" in user_input:
        print("Bot:", random.choice(responses["bye"]))
        break

    found = False
    for key in responses:
        if key in user_input:
            print("Bot:", random.choice(responses[key]))
            found = True
            break

    if not found:
        print("Bot: I don't understand.")
