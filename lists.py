#                       Indexed             Mutable         Duplicates      Ordered
# Strings                Yes                  No              Yes            Yes
# Lists                  Yes                  Yes             Yes            Yes


# foods = ["yam", "beans", "rice", "plantain", "spaghetti"]
# print(foods[0])
# print(foods[-1])

# foods[-1] = "macaroni"
# print(foods)


# foods = ["yam", "beans", "rice", "plantain", "rice", "spaghetti"]
# print(foods)
# foods = {"yam", "beans", "rice", "plantain", "rice", "spaghetti"}
# print(foods)

# inventory = {"yam": 5, "beans": 2, "plantain": 10, "rice": 5}
# print(inventory)


# shopping_list = ["spaghetti", "tomatoes", "liver", "groundnut oil", "seasoning", "spices", "pepper", "cinnamon"]
# print(shopping_list)


# print("seasoning" in shopping_list)

# shopping_list[2] = "chicken"
# print(shopping_list)

# shopping_list.append("onions")
# shopping_list.extend(("ginger", "garlic"))
# shopping_list.extend(("ginger",))
# shopping_list.extend(["ginger"])

# shopping_list.insert(2, "garlic")
# shopping_list.insert(0, "garlic")

# shopping_list.append("crayfish")
# shopping_list.remove("liver")
# print(shopping_list)

# list methods work in-place

# name = "Deji"
# name = name.upper()
# print(name)


# means_of_transport
# Create a list called means_of_transport containing the following means of transport:
# car, lorry, camel, ship, canoe 

# 1. Add "plane" to the end
# 2. Add "jet" inbetween "lorry" and "camel"
# 3. Check if "helicopter" is in the list
# 4. Remove "canoe" from the list
# 5. Change "lorry" to "van"
# 6. Add "helicopter" and "broom" at the same time to the list



# ------------------------------LIST SLICING---------------------------------------

# sports = ["Tennis", "Volleyball", "Football", "Golf", "Basketball", "Hockey"]

# print(sports[1:4])
# print(sports[1][3:6])
# print(sports[3][2:])
# print(sports[2][4:])

# sports[3] = "Skating"
# print(sports[1:4])
# print(sports[1:2])
# sports[1:4] = ["Skating"]
# sports[3] = ["Skating"]
# sports[2:] = ["Baseball", "Badminton"]
# print(sports)

# ------------------------------LIST SLICING---------------------------------------

# ------------------------------MISCELLANEOUS---------------------------------------
# sports = ["Tennis", "Volleyball", "Football", "Golf", "Basketball", "Hockey"]
# print(sports)
# print(len(sports))
# print(type(sports))  # <class 'list'>

# sports = ("Tennis", "Volleyball", "Football", "Golf", "Basketball", "Hockey")
# print(type(sports))
# sports = list(sports)
# print(type(sports))

# name = "David"
# # print(list(name))
# # name = list(name)
# # name_list = list(name)
# print(name)


# my_list = ["Bello", 3, 8.9, True, None]
# print(my_list)

# even_nos = [4, 8, 12, 6, 2]

# ------------------------------MISCELLANEOUS---------------------------------------


# ------------------------------REMOVING FROM A LIST---------------------------------------
# even_nos = [4, 8, 12, 6, 2, 12]
# even_nos.remove(12)
# even_nos.remove(12)
# print(even_nos)


# even_nos = [4, 8, 12, 6, 2, 12]
# # even_nos.pop()
# # even_nos.pop(2)
# popped_num = even_nos.pop(-3)
# print(even_nos)
# print(popped_num)

# sports = ["Tennis", "Volleyball", "Football", "Golf", "Basketball", "Hockey"]
# # popped_sport = sports.pop(3)
# popped_sport = sports.pop(100)
# print(sports)

# print(popped_sport)

# sports = ["Tennis", "Volleyball", "Football", "Golf", "Basketball", "Hockey"]
# del sports[-3]
# print(sports)


# sports = ["Tennis", "Volleyball", "Football", "Golf", "Basketball", "Hockey"]
# print(sports)
# del sports
# print(sports)  # NameError


# print(school_name)


# name = "Jane"
# del name
# print(name)
# ------------------------------REMOVING FROM A LIST---------------------------------------


# ------------------------------CLEAR A LIST---------------------------------------

# movies = ["Peaky Blinders", "End Game", "To kill a Monkey", "Devil is a Liar", "Monster", "Solo leveling", "Zootopia", "Barbie"]
# movies.clear()
# movies = []
# print(movies)


# ------------------------------CLEAR A LIST---------------------------------------



# ------------------------------SORTING A LIST---------------------------------------

movies = ["Peaky Blinders", "End Game", "To kill a Monkey", "Devil is a Liar", "Monster", "Solo leveling", "Zootopia", "Barbie"]
# movies.sort()
# movies.sort(reverse=True)
# print(movies)

# movies = ["Peaky Blinders", "End Game", "To kill a Monkey", "Devil is a Liar", "Monster", "Solo leveling", "Zootopia", "Barbie"]
# sorted_movies = sorted(movies)
# print(movies)
# print(sorted_movies)

# name = "blessing"
# print(sorted(name))
# print("".join(sorted(name)))


# names = ["Danny", "Daniel", "Dan", "Dante"]
# ["Daniel", "Danny", "Dan", "Dante"]
# ["Daniel", "Dan", "Danny", "Dante"]
# ["Dan", "Daniel", "Danny", "Dante"]
# names.sort()
# print(names)


# nums = [1, 10, 4]
# nums.sort()
# print(nums)


# nums = ["9", "10", "4"]  # lexicographically
# nums.sort()
# print(nums)

# nums = [57, 49, 52]

# nums = [9, 10, 4]
# nums.sort()
# print(nums)

# nums = ["9", "50", "4"]  # lexicographically
# nums.sort()
# print(nums)


# nums = ["10", "11", "19"]
# nums.sort()
# print(nums)


# nums = [89, 34, 289, 178, 23]
# nums.sort()
# print(nums)


# movies = ["Peaky Blinders", "End Game", "To kill a Monkey", "Devil is a Liar", "Monster", "Solo leveling", "Zootopia", "barbie"]
# # movies.sort()
# # movies.sort(key=str.lower)
# movies.sort(key=str.lower, reverse=True)
# print(movies)

# movies = ["Peaky Blinders", "End Game", "To kill a Monkey", "Devil is a Liar", "Monster", "Solo leveling", "Zootopia", "barbie"]
# print(sorted(movies, key=str.lower, reverse=True))


# ------------------------------SORTING A LIST---------------------------------------



# ------------------------------REVERSING A LIST---------------------------------------

# musicians = ["Davido", "Nathaniel Bassey", "Wizkid", "Hillsong", "Maverick Music", "GUC", "Ify Labels", "Frank Edwards", "Judikay", "Mercy Chinwo"]
# musicians.reverse()
# print(musicians)


# nums = [1, 2, 3]
# # nums.reverse()
# # print(nums)
# nums.sort(reverse=True)
# print(nums)


# nums = [2, 1, 3]
# # nums.reverse()
# # print(nums)  # 3, 1, 2
# nums.sort(reverse=True)
# print(nums)  # 3, 2, 1

# musicians = ["Davido", "Nathaniel Bassey", "Wizkid", "Hillsong", "Maverick Music", "GUC", "Ify Labels", "Frank Edwards", "Judikay", "Mercy Chinwo"]
# musicians = musicians[::-1]
# print(musicians)

# musicians = ["Davido", "Nathaniel Bassey", "Wizkid", 10, "Hillsong", "Maverick Music", "GUC", "Ify Labels", "Frank Edwards", "Judikay", "Mercy Chinwo"]

# musicians.sort()
# musicians = ["Davido", "Nathaniel Bassey", "Wizkid", "10", "Hillsong", "Maverick Music", "GUC", "Ify Labels", "Frank Edwards", "Judikay", "Mercy Chinwo"]

# musicians.sort()

# print(musicians)


# items = [True, 1, 12]
# items.sort()
# print(items)

# # items = [12.8, 1, 12]
# items = [12.0, 1, 12]  # 
# items.sort()
# print(items)
# ------------------------------REVERSING A LIST---------------------------------------



# ------------------------------COPY A LIST---------------------------------------

# import copy
# gadget_brands = ["Apple", "Itel", ["Tecno", "Samsung", "HP"], "Dell", "Lenovo", ["Haier Thermocool", "LG", "Snowsea"], "HiSense", "Toshiba", "Toyota"]

# gadget_brands_copy = gadget_brands.copy()

# print(id(gadget_brands))
# print(id(gadget_brands_copy))

# gadget_brands_copy = copy.copy(gadget_brands)
# gadget_brands_copy = copy.deepcopy(gadget_brands)
# print(id(gadget_brands[2]))
# print(id(gadget_brands_copy[2]))



# gadget_brands = ["Apple", "Itel", "Tecno", "Samsung", "HP", "Dell", "Lenovo", "Haier Thermocool", "LG", "Snowsea", "HiSense", "Toshiba", "Toyota"]
# gadget_brands_copy = copy.copy(gadget_brands)

# gadget_brands_copy.sort()

# print(gadget_brands)
# print(gadget_brands_copy)

# gadget_brands = ["Apple", "Itel", "Tecno", "Samsung", "HP", "Dell", "Lenovo", "Haier Thermocool", "LG", "Snowsea", "HiSense", "Toshiba", "Toyota"]
# gadget_brands_sorted = sorted(gadget_brands)

# print(gadget_brands)
# print(gadget_brands_sorted)

# ------------------------------COPY A LIST---------------------------------------

# ------------------------------JOIN LISTS---------------------------------------

# cars = ["Mitsubushi", "Ford", "Lexus", "Mercedes Benz", "Volkswagen", "Lamborghini", "Ferrari", "Rolls Royce"]
# more_cars = ["Tesla", "Jaguar", "Doge", "Chevrolet", "Nissan", "Beetle"]
# all_cars = []

# all_cars.extend(cars)
# all_cars.extend(more_cars)
# print(cars)
# print(more_cars)
# print(all_cars)


# all_cars = [*cars, *more_cars]
# print(all_cars)


# all_cars = cars + more_cars
# print(all_cars)

# print("; ".join(["Hello", "Hi"]))
# ------------------------------JOIN LISTS---------------------------------------


# ------------------------------NESTED LISTS---------------------------------------

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(matrix[1][1])
# print(matrix[-1][-1])

# print(matrix[0][0])

# matrix[2][1] = 18

# print(matrix)


# matrix[1][1] = matrix[1][0] + matrix[1][2]

# print(matrix)



# nested_list = [
#     ["Alice", "Bob"],
#     [10, 20, 30],
#     [True, False]
# ]

# print(nested_list[0][0][1:])

# nested_list[0].reverse()
# print(nested_list)
# print(nested_list[0])

# nested_list[1].append(50)
# print(nested_list)

# nested_list[0][0] = nested_list[0][0][::-1]
# nested_list[0][1] = nested_list[0][1][::-1]
# print(nested_list)


# ------------------------------NESTED LISTS---------------------------------------



# ------------------------------ASSIGNMENT CORRECTION----------------------------------


# 1. Create a list called fruits with items "apple", "banana", and "orange". Print the first item.

# fruits = ["apple", "banana", "orange"]
# print(fruits[0])

# 2. Create a list called colors with items "red", "green", "blue". Print the last item using negative indexing.
# colors = ["red", "green", "blue"]
# print(colors[-1])

# 3. Create a list called numbers with items from 1 to 10. Print items from index 3 to index 7 (inclusive of index 3, exclusive of 8).
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(numbers[3:8])

# 4. Create a list called alphabets with items "a", "b", "c", ..., "z". Print a slice from index -3 to the end.

# import string

# alphabets = list(string.ascii_lowercase)
# print(alphabets[-3:])

# 5. Create a list called ages with items 20, 30, 40. Change the value of the second item to 35.

# ages = [20, 30, 40]
# ages[1] = 35
# # ages[1:] = [35]
# print(ages)


# 6. Create a list called grades with items "A", "B", "C", "D". Replace the items from index 1 (inclusive) to index 3 (exclusive) with "X".
# grades = ["A", "B", "C", "D"]
# grades[1:3] = ["X"]
# print(grades)


# 7. Create a list called cities with items "New York", "London", "Paris". Insert "Tokyo" at the beginning of the list.

# cities = ["New York", "London", "Paris"]
# cities.insert(0, "Tokyo")

# 8. Create a list called fruits with items "apple", "banana", "cherry". Print the number of items in the list.

# fruits = ["apple", "banana", "cherry"]
# print(len(fruits))

# 9. Create a list called prices with items 10.5, 20.0, 15.75. Print the data type of the list.

# prices = [10.5, 20.0, 15.75]
# print(type(prices))

# 10. Create a list called mixed with items 10, "apple", True. Print the list.
# 11. Create a tuple called tuple_data with items "a", "b", "c". Convert the tuple into a list.

# # tuple_data = ("a", "b", "c")
# tuple_data = "a", "b", "c"
# list_data = list(tuple_data)
# print(list_data)

# 12. Create a list called books with items "Python", "Java". Append "JavaScript" to the end of the list.

# books = ["Python", "Java"]
# books.append("Javascript")
# print(books)


# 13. Create a list called names with items "Alice", "Bob", "Eve". Insert "Charlie" at index 1.

# names = ["Alice", "Bob", "Eve"]
# names.insert(1, "Charlie")
# print(names)

# 14. Create two lists called list1 and list2 with items 1, 2, 3 and 4, 5, 6 respectively. Extend list1 with list2.

# list1 = [1, 2, 3]
# list2 = [4, 5, 6]
# list1.extend(list2)
# print(list1)


# 15. Create a list called students with items "Alice", "Bob". Add items from a tuple ("Charlie", "David") to students.

# students = ["Alice", "Bob"]
# extra_students = ("Charlie", "David")
# students.extend(extra_students)
# print(students)

# 16. Create a list called colors with items "red", "green", "blue". Remove "green" from the list.

# colors = ["red", "green", "blue"]
# colors.remove("green")
# print(colors)

# 17. Create a list called numbers with items 10, 20, 30, 40. Use the del keyword to remove the item at index 2.

# numbers = [10, 20, 30, 40]
# del numbers[2]
# print(numbers)


# 18. Create a list called fruits with items "apple", "banana", "cherry". Clear the list.

# fruits = ["apple", "banana", "cherry"]
# fruits.clear()
# print(fruits)


# 19. Create a list called names with items "Zoe", "Alice", "Bob". Sort the list alphabetically.
# names = ["Zoe", "Alice", "Bob"]
# names.sort()
# print(names)


# 20. Create a list called ages with items 25, 35, 20. Sort the list in descending order.


# ages = [25, 35, 20]
# ages.sort(reverse=True)
# print(ages)

# 21. Sorting lists is CASE-SENSITIVE by default. Create a list called words with items 
# "Apple", "banana", "Orange". Sort the list in CASE-INSENSITIVE alphabetical order.

# words = ["Apple", "banana", "Orange"]
# words.sort(key=str.lower)
# print(words)

# 22. Create a list called numbers with items 1, 2, 3, 4. Print the list in reverse order.

# 23. Create a list called letters with items "a", "b", "c", "d". Print the list in reverse order using
# slicing.

# letters = ["a", "b", "c", "d"]
# letters = letters[::-1]
# print(letters)
# letters.reverse()
# print(letters)

# 24. Create a list called original with items "one", "two", "three". Create a copy of the list.
# import copy
# original = ["one", "two", "three"]
# duplicate = copy.copy(original)
# # print(duplicate)
# # print(id(original))
# # print(id(duplicate))
# duplicate = original.copy()
# print(id(original))
# print(id(duplicate))

# print(duplicate)

# 25. Create two lists called list1 with items "a", "b" and list2 with items "c", "d". Join list1 and 
# list2 together.

# list1 = ["a", "b"]
# list2 = ["c", "d"]
# # print(list1 + list2)
# list3 = [*list1, *list2]
# print(list3)

# 26. Access and print the second subject of the first person in the list.
# data = [
#     ["Alice", 25, ["Math", "Physics"]],
#     ["Bob", 30, ["Chemistry", "Biology"]],
#     ["Charlie", 35, ["History", "Geography"]]
# ]

# print(data[0][2][1])

#  27.	Access and print the first value in the list of numbers associated with "San Francisco".
# records = [
#     ["New York", [10, 20, 30]],
#     ["San Francisco", [40, 50, 60]],
#     ["Austin", [70, 80, 90]]
# ]
# print(records[1][1][0])


#  28.	Get the first e in Ayo’s gender and Get Ben’s age.
# group = [
#     ["Ayo", ["Female", 12]],
#     ["Ben", ["Male", 9]]
# ]

# print(group[0][1][0][1])
# print(group[1][1][1])


#  29.	Get the l in Nina’s gender and Get Tobi’s age
# records = [
#     ["Tobi", ["Male", [6]]],
#     ["Nina", ["Female", [7]]]
# ]

# print(records[1][1][0][-2])
# print(records[0][1][1][0])

#  30.	Get the two oo’s in X1’s 2nd mobility status (loose) together (slicing) and Get the battery percentage of R2
# robot_grid = [
#     ["R2", ["battery", [98]]],
#     ["R5", ["status", "active"]],
#     ["X1", [["joint", "loose"], "error"]]
# ]
# print(robot_grid[-1][-1][-2][-1][-4:-2])
# print(robot_grid[-3][-1][-1][-1])

# 31. Get the Five in the Jazz song title and Get the duration of the Jazz song
# playlist = [
#     ["Jazz", ["Take Five", 5.24]],
#     ["Pop", ["Blinding Lights", 3.20]],
#     ["Rock", ["Bohemian Rhapsody", 5.55]]
# ]
# print(playlist[0][1][0][-4:])
# print(playlist[0][1][-1])

#  32.	Get the letter v in Tiger’s category and Get the first letter of the Frog’s type
# animals = [
#     ["Elephant", ["Herbivore"]],
#     ["Tiger", ["Carnivore"]],
#     ["Frog", ["Amphibian"]]
# ]

# print(animals[-2][-1][-1][-4])
# print(animals[-1][-1][-1][0])
# ------------------------------ASSIGNMENT CORRECTION----------------------------------