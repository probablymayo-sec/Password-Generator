import string
import random

#############################################################################

def generate_password(min_length, numbers=True, special_characters=True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    characters = letters
    if numbers: 
        characters += digits
    if special_characters:
        characters += special

    pw = ""

    criteria = False
    has_number = False
    has_special = False

    while not criteria or len(pw) < min_length:
        new_char = random.choice(characters)
        pw += new_char

        if new_char in digits:
            has_number = True
        elif new_char in special:
            has_special = True

        criteria = True
        if numbers:
            criteria = has_number
        if special_characters:
            criteria = criteria and has_special
    
    return pw

#############################################################################

print("-"*50)
print("Hello! This is the Password Generator.")
print("\n")

minimum_length = int(input("Enter the minimum length: "))
has_numbers = input("Do you want the password to contain numbers (y/n)? : ").lower == 'y'
has_specials = input("Do you want the password to contain special characters (y/n)? : ").lower() == 'y'
pw = generate_password(minimum_length, has_numbers, has_specials)

print("-"*50)

print("Your password is: ", pw)
