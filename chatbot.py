while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hii!")
    elif user ==" how are you":
        print("Bot:I am fine, thanks! ")
    elif user =="bye":
        print("Bot : Goodbye")
        break
    else:
        print("Bot: I don't understand.")