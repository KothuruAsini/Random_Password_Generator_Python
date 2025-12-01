import string
import random

# Getting password length
length = int(input("Enter password length: "))
print("Choose character set for password from these:\n1. Digits\n2. Letters\n3. Special characters\n4. Exit")
characterList = []

# Getting character set for password
while True:
    choice = int(input("Pick a number: "))
    if choice == 1:
        characterList = string.ascii_letters  # Adding letters to possible characters
    elif choice == 2:
        characterList = string.digits  # Adding digits to possible characters
    elif choice == 3:
        characterList = string.punctuation  # Adding special characters to possible characters
    elif choice == 4:
        break
    else:
        print("Please pick a valid option!")

password = []
for i in range(length):
    # Picking a random character from our character list
    randomchar = random.choice(characterList)
    # appending a random character to password
    password.append(randomchar)

# printing password as a string
print("The random password is:", ''.join(password))
