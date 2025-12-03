# name = input("What is your name?: ")
# print(f"Hello, {name}")


# from datetime import datetime

# current_year = datetime.now().year

# age = input("How old are you now?: ")
# print(f"You are {age} years old")

# print(f"You were born in {current_year - int(age)}")

# PSL - Python Standard Library



# from getpass import getpass

# password = getpass("Enter your password: ")
# print(password)


# blind typing




# ---------------------------ASSIGNMENT CORRECTION------------------------------------
# 1. Write a program that asks the user for their name and then greets them with their 
# name: Print a greeting message that includes the user's name in the format "Hello, {name}!".

# name = input("What is your name?: ")
# print(f"Hello, {name}!")


# 2. Ask the user for their birth year and calculate their age. Print the user's age in the 
# format “You are {age} years old.”.

from datetime import datetime

# birth_year = input("What year were you born?: ")
# current_year = datetime.now().year
# age = current_year - int(birth_year)
# print(f"You are {age} years old.")


# birth_year = int(input("What year were you born?: "))
# current_year = datetime.now().year
# age = current_year - birth_year
# print(f"You are {age} years old.")


# num1 = input("Enter the first number: ")
# num2 = input("Enter the second number: ")
# # result = int(num1 + num2)
# result = int(num1) + int(num2)
# print(result)
# print(type(result))


# 3. Ask the user for their favourite color. Print a statement that includes the color in the format “Your favorite color is {favourite_color}.”.

# favorite_color = input("What is your favorite color?: ")
# print(f"Your favorite color is {favorite_color}.")


# 4. Ask the user to input some text and check if it is a palindrome. A palindrome is a word, phrase, or sequence that reads the same backwards as forwards, e.g. `madam` or `nurses run` or `121`.
# Print a statement in the format “It is {is_palindrome} that {text} is a palindrome.”. `is_palindrome` is either `True` or `False`.

# text = input("Enter some text here: ")
# text_lower = text.lower()
# is_palindrome = text_lower == text_lower[::-1]
# print(f"It is {is_palindrome} that {text} is a palindrome.")


# text = input("Enter some text here: ")
# is_palindrome = text.lower().replace(" ", "") == text[::-1].lower().replace(" ", "")
# # print debugging
# print(text.lower().replace(" ", ""))
# print(text[::-1].lower().replace(" ", ""))
# print(f"It is {is_palindrome} that {text} is a palindrome.")


# 5. Create a program that asks the user to input a password and checks if it meets certain criteria (at least 8 characters and not more than 30 characters).
# Print a statement in the format “It is {is_valid} that the password fulfils the criteria.”. `is_valid` is either `True` or `False`.
# Bonus point if you can hide the password input from displaying on the screen as clear text.

# password = input("Enter your password: ")
# # is_valid = 8 <= len(password) <= 30
# is_valid = len(password) >= 8 and len(password) <= 30

# is_valid = 8 <= len(password) and len(password) <= 30
# is_valid = 8 <= len(password) <= 30

# print(f"It is {is_valid} that the password fulfils the criteria.")


# 6. Write a program that asks the user for their weight (in kilograms) and height (in meters) and calculates their Body Mass Index (BMI). Calculate the BMI using the formula BMI = weight / (height ** 2). Round the BMI to 2 decimal places. Print a statement in the format “Your BMI is {BMI}”.

# weight = float(input("Enter your weight: "))
# height = float(input("Enter your height: "))
# body_mass_index = round(weight / (height ** 2), 2)
# print(f"Your BMI is {body_mass_index}")

# import math

# print(math.pow("8", "2"))

# ---------------------------ASSIGNMENT CORRECTION------------------------------------


# ---------------------------MAD LIBS 1------------------------------------

plural_noun1 = input("Enter a plural noun: ")
person_in_the_room_last_name = input("Enter the last name of a person in the room: ")
adjective1 = input("Enter an adjective: ")
noun1 = input("Enter a noun: ")
noun2 = input("Enter another noun: ")
part_of_the_body1 = input("Enter a part of the body: ")
part_of_the_body2 = input("Enter another part of the body: ")
plural_noun2 = input("Enter a plural noun: ")
noun3 = input("Enter a noun: ")
noun4 = input("Enter another noun: ")
exclamation1 = input("Enter an exclamation: ")
noun5 = input("Enter a noun: ")
noun6 = input("Enter another noun: ")
noun7 = input("Enter another noun: ")
verb1 = input("Enter a verb: ")
noun8 = input("Enter a noun: ")
adjective2 = input("Enter an adjective: ")
noun9 = input("Enter a noun: ")


story = f"""A one-act play to be performed by two {plural_noun1} in this room.
PATIENT: Thank you so very much for seeing me, Doctor {person_in_the_room_last_name}, on such {adjective1} notice.
DENTIST: What is your problem, young {noun1}?
PATIENT: I have a pain in my upper {noun2}, which is giving me a severe {part_of_the_body1} ache.
DENTIST: Let me take a look. Open your {part_of_the_body2} wide. Good. Now I am going to tap your {plural_noun2} with my {noun3}.
PATIENT: Shouldn't you give ma a/an {noun4} killer?
DENTIST: It's not necessary yet. {exclamation1}. I think I see a/an {noun5} in your upper {noun6}
PATIENT: Are you going to pull my {noun7} out?
DENTIST: No. I am going to {verb1} your tooth and put it in a temporary {noun8}
PATIENT: When do I come back for the {adjective2} filling?
DENTIST: A day after I cash your {noun9}.
"""

print(story)

# ---------------------------MAD LIBS 1------------------------------------

