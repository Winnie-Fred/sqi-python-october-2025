# with open("test_file.txt", "r") as f:
#     # print(f.read())
#     # contents = f.read()
#     # print(contents[-1])
#     # print(f.readlines())
#     lines = f.readlines()
#     print(lines[-1])


# with open("new_file.txt", "w") as f:
#     f.write("""Thiiiiiiiiiiiiiiiiiiiiis file was created by Python.
# We are learning the open function
# And how to work with files in Python""")


# with open("new_file.txt", "a") as f:
#     f.write("\nThis was appended.")

# with open("test_file.txt", "r", encoding="utf-8") as f:  
#     lines = f.readlines()
   
#     for line_no, line in enumerate(lines, start=1):
#         print(f"Line {line_no}: {line.strip()}")


# with open("test_file.txt", "r", encoding="utf-8") as f:  
#     lines = f.readlines()
   
#     i = 0
#     while i < len(lines):
#         line = lines[i]
#         print(f"Line {i+1}: {line.strip()}")
#         i += 1


# # -------------------------------------------------
# # EXERCISE 1:
# # Open the file "sample.txt" in read mode.
# # Print out the entire file contents.

# with open("sample.txt", "r") as f:  
#     print(f.read())

# # ----------------------------------------------------------

# # EXERCISE 2:
# # Open "sample.txt" again, but this time print only the first line.
# with open("sample.txt", "r") as f:  
    
#     first_line = f.readline()
#     print(first_line)
 


# # with open("test_file.txt", "w") as f:    
# #     f.write("""My name is Adedeji JOHN
# # I live at number 1 Cobble bank
# # Manchester
# # United Kingdom.
# # """)
    

# # ----------------------------------------------------------

# # EXERCISE 3:
# # Read all the lines in "sample.txt" into a list called lines.
# # Then print the last line in the file.
# with open("sample.txt", "r") as f:  
#     lines = f.readlines()
#     print(lines)
#     print(lines[-1])
    
# # ----------------------------------------------------------

# # EXERCISE 4:
# # Create a new file called "notes.txt" using write mode.
# # Write three lines into it (each ending with a newline):
# #   - "Python file test"
# #   - "We are learning to write files"
# #   - "This is the third line"

# with open("notes.txt", "w") as f:    
#     f.write("""  - "Python file test"
#   - "We are learning to write files"
#   - "This is the third line" """)
    
# # ----------------------------------------------------------

# # EXERCISE 5:
# # Open "notes.txt" again in append mode.
# # Add one more line that says:
# #   "This line was appended."
# with open("notes.txt", "a") as f:   
#     f.write('\n  - "This line was appended".')
# # ----------------------------------------------------------

# # EXERCISE 6:
# # Open "notes.txt" again in read mode.
# # Print all its contents to confirm the new line was appended.
# with open("notes.txt", "r") as f:   
#     print(f.read())

# # ----------------------------------------------------------

# # EXERCISE 7:
# # Read all lines from "sample.txt".
# # Using a for loop with enumerate, print each line like this:
# #   Line 1: <the line>
# #   Line 2: <the line>
# # Strip out the newline characters when printing.
# with open("sample.txt", "r") as f:  
    
#     lines = f.readlines()
#     for line_no, line in enumerate(lines, start=1): 
#         print(f"{line_no}: {line}")
    
# # ----------------------------------------------------------

# # EXERCISE 8:
# # Do the same as Exercise 7, but using a while loop instead of for loop.
# with open("sample.txt", "r") as f:  
#     lines = f.readlines()
    
#     i = 0
#     while i < len(lines):
#         line = lines[i]
#         print(f"{i+1}: {line}")
#         i += 1
    
    
# # ----------------------------------------------------------

# # EXERCISE 9:
# # Open "notes.txt" in read mode.
# # Count how many lines are in the file and print:
# #   "notes.txt has X lines"

# with open("notes.txt", "r") as f:    
#     lines = len(f.readlines())
#     print(f"note.txt has {lines} lines")
# # ----------------------------------------------------------


# # ------------------------------------------MODULES AND PACKAGES------------------------------------------

# # A module is a file containing Python code. It can define functions, classes, and variables.
# # A package is a collection of modules organized in a directory hierarchy.

# # __init__.py files are used to mark directories on disk as Python package directories.



# # ------------------------------------------MODULES AND PACKAGES------------------------------------------


# -----------------------------------------------PSL-------------------------------------------------
# PSL - Python Standard Library
# The Python Standard Library is a collection of modules and packages that come bundled with Python.


# ############################ Working with datetime module ############################

# from datetime import datetime
# print(datetime.now())

# import datetime

# current_date = datetime.datetime.now()
# # print(current_date)

# three_days = datetime.timedelta(days=3)
# three_days_from_now = current_date + three_days
# print(three_days_from_now)


# one_week = datetime.timedelta(weeks=1)
# one_week = datetime.timedelta(days=7)
# one_week_from_now = current_date + one_week
# print(one_week_from_now)


# DD-YY-MM format
# strftime converts a datetime object to a string in a specified format.
# strftime -> datetime object -> string
# formatted_date = current_date.strftime("%d-%m-%Y")
# print(formatted_date)
# formatted_date = current_date.strftime("%d/%m/%Y")
# print(formatted_date)
# formatted_date = current_date.strftime("%d/%m/%Y %H:%M:%S")
# formatted_date = current_date.strftime("%d/%m/%Y %H:%M")
# print(formatted_date)


# date = "01-01-2023 12:00:00"
# date = datetime.datetime.strptime(date, "%d-%m-%Y %H:%M:%S")

# date_one_year_ago = date - datetime.timedelta(days=365)
# print(date_one_year_ago)

# print(date)
# ############################ Working with datetime module ############################



# ############################ Working with math module ############################


# import math

# print(math.sqrt(16))

# print(math.pi)

# print(math.log10(1000))

# print(math.pow(2, 3))



# from math import sqrt, pi, log 


# ############################ Working with math module ############################



# -----------------------------------------------PSL-------------------------------------------------


# -----------------------------------------------ASSIGNMENT-------------------------------------------------
# -----------------------------SECTION: DATETIME (examples of input -> output)-----------------------------
# Exercise D1 — current_year()
# Task: Return the current year as an integer using the datetime module.
# Example runs (assuming today is Oct 10, 2025):
# Input: current_year()
# Output: 2025
# Input: type(current_year())
# Output: <class 'int'>

# from datetime import datetime
# def current_year(): 
#     return datetime.now().year
# print(current_year())
# print(type(current_year()))


# Exercise D2 — add_days_to_literal(days)
# Task: Start from the literal string "01-01-2023 12:00:00", add `days` days, return string formatted as "%d-%m-%Y %H:%M:%S".
# Example runs:
# Input: add_days_to_literal(1)
# Output: '02-01-2023 12:00:00'
# Input: add_days_to_literal(365)
# Output: '01-01-2024 12:00:00'
# Input: add_days_to_literal(-1)
# Output: '31-12-2022 12:00:00'

# from datetime import datetime, timedelta

# def add_days_to_literal(days: int):  
#     start_date = "01-01-2023 12:00:00"
#     # strptime -> str to datetime
#     # strftime -> datetime to str
#     print(type(start_date))
#     start_date = datetime.strptime(start_date, "%d-%m-%Y %H:%M:%S")
#     print(type(start_date))

#     days = timedelta(days=days)
#     return start_date + days

# print(add_days_to_literal(1))
# print(add_days_to_literal(365))
# print(add_days_to_literal(-1))


# from datetime import datetime

# Exercise D3 — format_now_short(fmt)
# Task: Format current local date/time with fmt. If fmt is empty or None, use '%d/%m/%Y %H:%M'.
# Example runs (assuming current date/time 2025-10-10 14:05):
# Input: format_now_short('%Y-%m-%d')
# Output: '2025-10-10'

# def format_now_short(fmt='%d/%m/%Y %H:%M'):
#     now = datetime.now()
#     return now.strftime(fmt)

# print(format_now_short())
# print(format_now_short('%Y-%m-%d'))

# Exercise D4 — parse_known_format(s)
# Task: Accepts one format and returns a datetime object. 
# - '%d-%m-%Y %H:%M:%S' (date + time)
# Example runs:
# Input: parse_known_format('01-01-2023 12:00:00')
# Output: datetime.datetime(2023, 1, 1, 12, 0, 0)
# Input: parse_known_format('31-12-2022 23:59:59')
# Output: datetime.datetime(2022, 12, 31, 23, 59, 59)

# from datetime import datetime


# def parse_known_format(s):
#     return datetime.strptime(s, '%d-%m-%Y %H:%M:%S')

# print(parse_known_format('01-01-2023 12:00:00'))
# print(parse_known_format('31-12-2022 23:59:59'))
# -----------------------------SECTION: MATH (simple examples)-----------------------------
# Exercise M3 — my_sqrt(x)
# Task: Return square root using math.sqrt; if x < 0 raise ValueError('negative input').
# Example runs:
# Input: my_sqrt(16)
# Output: 4.0
# Input: my_sqrt(2)
# Output: 1.4142135623730951
# Input: my_sqrt(-1)
# Output: ValueError('negative input')


# Exercise M4 — pi_rounded(decimals)
# Task: Return math.pi rounded to `decimals` places using built-in round().
# Example runs:
# Input: pi_rounded(2)
# Output: 3.14
# Input: pi_rounded(5)
# Output: 3.14159


# Exercise M5 — log10_of(n)
# Task: Return base-10 logarithm using math.log10; if n <= 0 raise ValueError('non-positive input').
# Example runs:
# Input: log10_of(1000)
# Output: 3.0
# Input: log10_of(0.1)
# Output: -1.0
# Input: log10_of(0)
# Output: ValueError('non-positive input')


# Exercise M6 — power_using_math(base, exp)
# Task: Compute base ** exp using math.pow and return the result as a float.
# Example runs:
# Input: power_using_math(2, 3)
# Output: 8.0
# Input: power_using_math(9, 0.5)
# Output: 3.0
# -----------------------------------------------ASSIGNMENT-------------------------------------------------



# -------------------THIRD PARTY LIBRARIES-------------------------------
# 3rd party libs are installed through a package manager called pip
# virtual environment
# 1. Create a folder
# 2. Enter the folder
# 3. Create a virtual environment - python -m venv .venv
# 4. Activate the virtual environment - .venv\Scripts\activate (Windows) or source .venv/bin/activate (Mac and Linux)
# 5. Install dependencies (3rd party libs)
# 6. Write the code

# -------------------THIRD PARTY LIBRARIES-------------------------------



# --------------------------ASSIGNMENT CORRECTION---------------------------------


# from datetime import datetime, timedelta



# Exercise D3 — format_now_short(fmt)
# Task: Format current local date/time with fmt. If fmt is empty or None, use '%d/%m/%Y %H:%M'.
# Example runs (assuming current date/time 2025-10-10 14:05):
# Input: format_now_short('%Y-%m-%d')
# Output: '2025-10-10'


# Exercise D4 — parse_known_format(s)
# Task: Accepts one format and returns a datetime object. 
# - '%d-%m-%Y %H:%M:%S' (date + time)
# Example runs:
# Input: parse_known_format('01-01-2023 12:00:00')
# Output: datetime.datetime(2023, 1, 1, 12, 0, 0)
# Input: parse_known_format('31-12-2022 23:59:59')
# Output: datetime.datetime(2022, 12, 31, 23, 59, 59)

# -----------------------------SECTION: MATH (simple examples)-----------------------------
# Exercise M3 — my_sqrt(x)
# Task: Return square root using math.sqrt; if x < 0 raise ValueError('negative input').
# Example runs:
# Input: my_sqrt(16)
# Output: 4.0
# Input: my_sqrt(2)
# Output: 1.4142135623730951
# Input: my_sqrt(-1)
# Output: ValueError('negative input')
# import math
# # while True: 
# #     x = int(input("Enter a number: "))
# #     def my_sqrt(x): 
# #         if x < 0:   
# #             raise ValueError("negative number") 
# #         else:   
# #             return math.sqrt(x)
# #     print(my_sqrt(x))
# #     break
        
# def my_sqrt(x): 
#     if x < 0:   
#         raise ValueError("negative number")
#     else:
#         return math.sqrt(x)
# print(my_sqrt(16))
# print(my_sqrt(2))
# # print(my_sqrt(-1))


# # Exercise M4 — pi_rounded(decimals)
# # Task: Return math.pi rounded to decimals places using built-in round().
# # Example runs:
# # Input: pi_rounded(2)
# # Output: 3.14
# # Input: pi_rounded(5)
# # Output: 3.14159

# def pi_rounded(decimals):   
#     return round(math.pi,decimals)
# print(pi_rounded(2))
# print(pi_rounded(5))


# # Exercise M5 — log10_of(n)
# # Task: Return base-10 logarithm using math.log10; if n <= 0 raise ValueError('non-positive input').
# # Example runs:
# # Input: log10_of(1000)
# # Output: 3.0
# # Input: log10_of(0.1)
# # Output: -1.0
# # Input: log10_of(0)
# # Output: ValueError('non-positive input')
# def log10_of(n):    
#     if n <= 0:  
#         raise ValueError("non positive input")
#     else:
#         return math.log10(n)
# print(log10_of(1000))
# print(log10_of(0.1))
# # print(log10_of(0))



# # Exercise M6 — power_using_math(base, exp)
# # Task: Compute base ** exp using math.pow and return the result as a float.
# # Example runs:
# # Input: power_using_math(2, 3)
# # Output: 8.0
# # Input: power_using_math(9, 0.5)
# # Output: 3.0
# def power_using_math(base, exp):  
#     return math.pow(base,exp)
# print(power_using_math(2,3))
# print(power_using_math(9,0.5))

# # -----------------------------------------------ASSIGNMENT-------------------------------------------------
# --------------------------ASSIGNMENT CORRECTION---------------------------------
