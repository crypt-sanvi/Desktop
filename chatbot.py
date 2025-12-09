print("Hello! I'm your simple chatbot.")
print("Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello there! How can I help?")
    elif user == "how are you":
        print("Bot: I'm good! Thanks for asking.")
    elif user == "what is your name":
        print("Bot: I'm a Python chatbot you created!")
    elif user == "bye":
        print("Bot: Bye! Have a great day!")
        break
    else:
        print("Bot: I don't understand that yet.")
