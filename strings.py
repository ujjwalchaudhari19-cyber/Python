# Ask user for their name
name = input("What's your name? ").strip().title()

# Split user's name intro first name and last name
name  = name.split(" ")

# Say hello to user
print(f"Hello, {name}")