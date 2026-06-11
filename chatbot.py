responses = {
    "hello" : "Hi there!",
    "hi" : "Hello! How can I help you?",
    "hey" : "Hey, What's up?",
    "how are you" : "I'm doing great! How about you?",
    "i need help" : "Sure, what can i assist you with?",
    "who are you" : "I'm your AI chatbot. You can talk to me about anything.",
    "what is your name" : "I'm your AI chatbot assistant",
    "who made you" : "I was made by a python developer, Meerab",
    "bye" : "Goodbye! Have a great day.",
    "goodbye" : "Goodbye! See you soon."
}

print("Bot: Welcome!")
while True: 
    user_reply = input("user: ").lower().strip()
    if user_reply == "quit":
       print("Bot: exiting...")
       break
    AI_response = responses.get(user_reply, "I'm sorry, i am not able to understand you.")
    print(f"Bot: {AI_response}")