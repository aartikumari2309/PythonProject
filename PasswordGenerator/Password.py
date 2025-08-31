import random
import string

# Ask the user for password length
length = int(input("Enter the length of the password: "))

# Make a string of all possible characters
all_characters = string.ascii_letters + string.digits + string.punctuation

# Generate a random password of the given length
password = ''.join(random.choice(all_characters) for _ in range(length))

# Display the password
print("Your password is:", password)