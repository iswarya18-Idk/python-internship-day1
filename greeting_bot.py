
print("===== WELCOME TO GREETING BOT =====")

while True:

    name = input("\nEnter your name (or type bye to exit): ")

    name = name.strip()

    if name.lower() == "bye":
        print("Goodbye! Have a wonderful day!")
        break

    elif name == "":
        print("Please enter your name!")

    else:
        print(f"Hello {name}! Welcome to Python Programming!")
