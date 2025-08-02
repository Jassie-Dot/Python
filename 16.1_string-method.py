# Vlidate user input excersise
# 1. username is no more than 12 characters.
# 2. username must not contain spaces.
# 3. username must not contain digits.

username = input("Enter your username...")
if len(username) > 12:
    print(f"{username}, can't be more than 12 digits.")
elif not username.find(" ")==-1:
    print(f"{username}, can't contain spaces...")
elif not username.isalpha():
    print(f"{username} can't contain numbers.")
else:
    print(f"Welcome, {username}.")
