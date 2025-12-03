# with open("for_loops.py", "r") as f:
#     contents = f.read()


# print(contents)


# with open("does_not_exist.txt", "w") as f:
#     f.write("""This is a new line added using Python.
# This is the 2nd line.
# And this is the 3rd line.
# """)
    
# with open("new_file.txt", "a") as f:
#     f.write("This line was appended")

# with - context manager


# f = open("does_not_exist.txt", "r")

# contents = f.read()

# print(contents)

# f.close()

# FILE_NAME = "nonexistent_file.py"
# try:
#     with open(FILE_NAME, "r") as f:
#         contents = f.read()
# except FileNotFoundError:
#     with open(FILE_NAME, "w") as f:
#         f.write("")
# else:
#     print(contents)

# FILE_NAME = "qwerty.py"

# contents = None

# try:
#     f = open(FILE_NAME, "r")
#     contents = f.read()
# except FileNotFoundError:
#     print("File not found")
# else:
#     if contents is not None:
#         print("this will not run")
#         f.close()



# with open("for_loops.py", "r") as f:
#     contents = f.readlines()


# for line in contents:
#     print(line)
#     print()
#     print()
#     print()


# with open("nonexistent_file.py", "r") as f:
#     lines = f.readlines()

# print(lines)


# with open("nonexistent_file.py", "r") as f:
#     line = f.readline()
#     print(line)
#     line = f.readline()
#     print(line)
#     line = f.readline()
#     print(line)
#     line = f.readline()
#     print(line)


import os

# ----------------------ASSIGNMENT---------------------

# # -------------------------------------------------
# # EXERCISE 1:
# # Open the file "sample.txt" in read mode.
# # Print out the entire file contents.


# # ----------------------------------------------------------

# # EXERCISE 2:
# # Open "sample.txt" again, but this time print only the first line.
    

# # ----------------------------------------------------------

# # EXERCISE 3:
# # Read all the lines in "sample.txt" into a list called lines.
# # Then print the last line in the file.

    
# # ----------------------------------------------------------

# # EXERCISE 4:
# # Create a new file called "notes.txt" using write mode.
# # Write three lines into it (each ending with a newline):
# #   - "Python file test"
# #   - "We are learning to write files"
# #   - "This is the third line"


    
# # ----------------------------------------------------------

# # EXERCISE 5:
# # Open "notes.txt" again in append mode.
# # Add one more line that says:
# #   "This line was appended."

# # ----------------------------------------------------------

# # EXERCISE 6:
# # Open "notes.txt" again in read mode.
# # Print all its contents to confirm the new line was appended.


# # ----------------------------------------------------------

# # EXERCISE 7:
# # Read all lines from "sample.txt".
# # Using a for loop with enumerate, print each line like this:
# #   Line 1: <the line>
# #   Line 2: <the line>
# # Strip out the newline characters when printing.
    
# # ----------------------------------------------------------

# # EXERCISE 8:
# # Do the same as Exercise 7, but using a while loop instead of for loop.

    
# # ----------------------------------------------------------

# # EXERCISE 9:
# # Open "notes.txt" in read mode.
# # Count how many lines are in the file and print:
# #   "notes.txt has X lines"
# ----------------------ASSIGNMENT---------------------



# There are 2 groups of libs
# - PSL - Python Standard Library
# - Third-party libs


# --------------------------------------DATETIME----------------------------------------------


# ==================
# from str to datetime -> strptime
# from datetime to str -> strftime
# ==================


# import datetime


# now = datetime.datetime.now()

# print(now)

# print(now.strftime("%d/%m/%Y, %H:%M:%S"))
# print(now.strftime("%Y/%m/%d, %H:%M:%S"))
# print(now.strftime("%Y-%m-%d"))
# print(now.strftime("%Y-%m-%d %H:%M"))
# print(now.strftime("%H:%M"))
# print(now.strftime("%D"))
# print(now.strftime("%Y"))

# now = datetime.datetime.now()
# birth_date_str = input("Enter your birthdate e.g (09, March): ").strip()

# current_year = now.year

# birth_date = datetime.datetime.strptime(f"{birth_date_str}, {current_year}", "%d, %B, %Y")

# if birth_date.date() < now.date():
#     print("Your birthday has passed this year")
# elif birth_date.date() == now.date():
#     print("Happy birthday to you!!! 🎉")
# else:
#     print("Your birthday is coming.")



# --------------------------------------DATETIME----------------------------------------------



# --------------------------------------MATH----------------------------------------------

# import math

# print(math.pi)
# print(math.e)

# print(math.sin(math.radians(90)))
# print(math.sin(math.radians(60)))
# print(math.tan(math.radians(60)))

# print(math.log10(100))
# print(math.log10(1000))

# --------------------------------------MATH----------------------------------------------





# --------------------------------------THIRD PARTY LIBS----------------------------------------------


# Pypi - python package index

# pip - python package manager - pip install python (recursive acronym)


# http response-request cycle



# 1. Create a folder - `mkdir folder_name`
# 2. Enter into the folder - `cd folder_name`
# 3. Create a virtual env - `python -m venv .venv` or `python3 -m venv .venv`
# 4. Activate the virtual env - `source .venv/bin/activate` or `.venv\Scripts\activate`
# 5. Install your dependencies e.g. bs4, requests using `pip install bs4 requests`
# 6. Scrape any site of your choice.

# --------------------------------------THIRD PARTY LIBS----------------------------------------------
