print("Welcome to AI Study Assistant!")

while True:
    user = input("Ask me something (or type 'exit'): ")

    if user.lower() == "exit":
        print("Goodbye!")
        break

    elif "study" in user.lower():
        print("Tip: Break your study time into 25-minute sessions.")
    
    elif "math" in user.lower():
        print("Practice daily and focus on understanding, not memorizing.")
    
    else:
        print("I'm still learning! Try asking something else.")
