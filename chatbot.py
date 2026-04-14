import pandas as pd

data = pd.read_csv("ChatBot_Dataset.csv")

print("Chatbot is ready! Type 'exit' to stop.")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Goodbye!")
        break

    found = False

    for i in range(len(data)):
        question = str(data['question'][i]).lower()

        if user_input == question:
            print("Bot:", data['answer'][i])
            found = True
            break

    if not found:
        print("Bot: Sorry, I don't know the answer to that.")