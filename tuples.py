#                           Mutable             Ordered         Indexed         Allow Duplicates
# 1. Strings                  No                 Yes               Yes              Yes
# 2. Lists                    Yes                Yes                Yes             Yes
# 3. Tuples                   No                 Yes                Yes             Yes


# my_tuple = ("John", "Ivy", "Ken")
# print(my_tuple)
# print(type(my_tuple))

# # my_tuple[0] = "Jack"
# print(my_tuple[0])



# my_tuple = ("John", "Ivy", "Ken", "John")
# my_tuple = ("John", "John", "Ken", "John")
# print(my_tuple)


# my_list = ("John", "Jane", ["Ken", "Ivy"])

# my_list[-1][-1] = "Sarah"

# print(my_list)


# my_list = ["John", "Jane", ("Ken", "Ivy")]

# my_list[-1][-1] = "Sarah"


# detergent_brands = ("Omo", "Viva", "Klin", "Ariel", "Sunlight", "Good Mama", "WAW!", "Magik",)
# print(type(detergent_brands))
# detergent_brands = ("Omo")
# # detergent_brands = ("Omo",)
# detergent_brands = "Omo",
# print(type(detergent_brands))



# my_pos = (4, 5)
# horizontal_distance = 6
# my_pos[0] = my_pos[0] + horizontal_distance
# my_pos += horizontal_distance


# my_pos = (4, 5)
# horizontal_distance = 6
# new_pos = my_pos[0] + horizontal_distance, my_pos[1]
# print(new_pos)


# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)

# print(len(WHITE))


# stationery = ["pen", "pencil", "sharpener", "eraser", "crayon", "glue", "scissors", "stapler"]
# print(type(stationery))
# stationery = tuple(stationery)
# print(type(stationery))



# clothing = ["shirt", "shorts", "trousers", "skirts", "bag", "towels", "socks", "shoes"]
# clothing = ("shirt", "shorts", "trousers", "skirts", "bag", "towels", "socks", "shoes")
# print(clothing * 6)


# stationery = ("pen", "pencil", "sharpener", "eraser", "crayon", "glue", "scissors", "stapler")
# stationery = list(stationery)
# stationery.remove("pen")
# stationery = tuple(stationery)
# print(stationery)



# stationery = ("pen", "pencil", "sharpener", "eraser")
# more_stationery = "crayon", "glue", "scissors", "stapler"

# all_stationery = stationery + more_stationery

# print(all_stationery)



# --------------------------------UNPACKING A TUPLE--------------------------------

# fruits = ("apple", "banana", "cherry")
# # (green, yellow, red) = fruits
# green, yellow, red = fruits

# print(green)
# print(yellow)
# print(red)

# fruits = ("apple", "banana", "cherry")
# green, _, red = fruits

# print(green)
# print(_)
# print(red)

# fruits = ("apple", "banana", "cherry")
# green, _, _ = fruits
# green = "apple"
# _ = "banana"
# _ = "cherry"

# print(green)
# print(_)



# hobbies = ("singing", "dancing", "reading", "travelling", "eating", "partying", "sleeping")

# singing, dancing, _, _, _, partying, sleeping = hobbies
# singing, dancing, *_, partying, sleeping = hobbies
# singing, dancing, *others, partying, sleeping = hobbies

# print(others)

# record = ("Jane", (32, "Manager"), ["HR", "Finance"])

# person_name, age_pos, depts = record
# age, pos = age_pos
# dept1, dept2 = depts
# print(age)
# print(pos)
# print(dept1)
# print(dept2)


# record = ("Jane", (32, "Manager"), ["HR", "Finance"])
# name, (age, pos), (dept1, dept2) = record
# # _, (age, pos), _ = record
# # name, [age, pos], [dept1, dept2] = record
# # name, age, pos, dept1, dept2 = record
# print(name)
# print(age)
# print(pos)
# print(dept1)
# print(dept2)


record = ("John", ("Engineering", (28, "Software Developer")), ["Python", "C++", "Docker"])
name, (dept, (age, profession)), (lang1, lang2, lang3) = record
print(name)
print(dept)
print(age)
print(profession)
print(lang1)
print(lang2)
print(lang3)



["something", "another_thing"]


# --------------------------------UNPACKING A TUPLE--------------------------------