predefined_que= {
    "hello": "Greetings! How may I assist you today?",

    "hi": "Hello! It's a pleasure to interact with you.",

    "how are you": "I'm functioning perfectly and ready to assist you.",

    "your name": "I am LogicBot, a rule-based conversational assistant.",

    "what is ai": "Artificial Intelligence refers to systems designed to simulate human reasoning and decision-making.",

    "what can you do": "I can answer predefined questions, provide information, and demonstrate rule-based decision making.",

    "who created you": "I was developed using Python as part of a rule-based chatbot project.",

    "python": "Python is a versatile, high-level programming language widely used in software development, data science, and artificial intelligence.",

    "machine learning": "Machine Learning is a branch of Artificial Intelligence that enables systems to learn patterns from data.",

    "thank you": "You're welcome. I'm glad I could assist you.",

    "good morning": "Good morning! I hope you have a productive day ahead.",

    "good afternoon": "Good afternoon! How may I assist you today?",

    "good evening": "Good evening! I hope your day is going well.",

    "bye": "Thank you for the conversation. Have a wonderful day!"
}

print("===================================================================")
print("   Rule Based Chatbot   ")
print("   Type 'exit' to quit   ")
print("===================================================================")
while True:
 char = input("you: ")
 char = char.strip().lower()
 if char=='exit':
  print("chat: Goodbye!")
  break
 response = predefined_que.get(char, "sorry, i didnt understand.")
 print("chat : ", response)

 