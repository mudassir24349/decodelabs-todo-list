import secrets
import string
import math

password = ''

letters = string.ascii_letters
numbers = string.digits
special_characters = string.punctuation

while True:
    try:
        length = int(input("Enter the length of desired Password: --> "))
        if length < 15 or length > 64:
            print("Password length must be at least 15 and at most 64 characters.")
        else:
            break
    except ValueError:
        print("Value Error... Please try again.")

everything = letters + numbers + special_characters
password = ''.join(secrets.choice(everything) for _ in range(length))

print(f"\nGenerated Password: {password}")
print(f"Length: {len(password)} characters")

E = length * math.log2((len(everything)))
print(f"Entropy: {E:.2f}")