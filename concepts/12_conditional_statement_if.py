"""
Conditional statement 'if': We can execute block of code based on the condition
"""

print("Using only 'if-block':")
print("-"*20)
# ----------------

x = 10
if x == 10:
    print("x is equal to 10 line-1")
    print("x is equal to 10 line-2")
    print("x is equal to 10 line-3")
    print("x is equal to 10 line-4")
    print("x is equal to 10 line-5")
if x > 10:
    print("x is greater than 10 line-1")
    print("x is greater than 10 line-2")
    print("x is greater than 10 line-3")
    print("x is greater than 10 line-4")
    print("x is greater than 10 line-5")
if x < 10:
    print("x is less than 10 line-1")
    print("x is less than 10 line-2")
    print("x is less than 10 line-3")
    print("x is less than 10 line-4")
    print("x is less than 10 line-5")

print("#"*40, end="\n\n")
################################

print("Using 'if-elif-block':")
print("-"*20)
# ----------------

x = 10
if x == 10:
    print("x is equal to 10 line-1")
    print("x is equal to 10 line-2")
    print("x is equal to 10 line-3")
    print("x is equal to 10 line-4")
    print("x is equal to 10 line-5")
elif x > 10:
    print("x is greater than 10 line-1")
    print("x is greater than 10 line-2")
    print("x is greater than 10 line-3")
    print("x is greater than 10 line-4")
    print("x is greater than 10 line-5")
elif x < 10:
    print("x is less than 10 line-1")
    print("x is less than 10 line-2")
    print("x is less than 10 line-3")
    print("x is less than 10 line-4")
    print("x is less than 10 line-5")

print("#"*40, end="\n\n")
################################

print("Using 'if-elif-else-block':")
print("-"*20)
# ----------------

x = 10
if x == 10:
    print("x is equal to 10 line-1")
    print("x is equal to 10 line-2")
    print("x is equal to 10 line-3")
    print("x is equal to 10 line-4")
    print("x is equal to 10 line-5")
elif x > 10:
    print("x is greater than 10 line-1")
    print("x is greater than 10 line-2")
    print("x is greater than 10 line-3")
    print("x is greater than 10 line-4")
    print("x is greater than 10 line-5")
else:
    print("x is less than 10 line-1")
    print("x is less than 10 line-2")
    print("x is less than 10 line-3")
    print("x is less than 10 line-4")
    print("x is less than 10 line-5")

print("#"*40, end="\n\n")
################################

print("Using 'if-block' with strings:")
print("-"*20)
# ----------------

my_string = "Python"
print("my_string = ", my_string, end="\n\n")

if (my_string == "Python") and ("th" in my_string):
    print("All conditions are true")

print("#"*40, end="\n\n")
################################


print("Using 'if-block' with list/tuple/any-other-collections:")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3"]
print("my_list = ", my_list, end="\n\n")

if my_list == ["emp-1", "emp-2", "emp-3"]:
    print("Entire list is matching")

if "emp-3" in my_list:
    print("Employee name 'emp-3' is in list'")

print("#"*40, end="\n\n")
################################

print("Using 'if-block' with dictionaries:")
print("-"*20)
# ----------------

my_dictionary = {"course": "python", "mode":"online", "trainer": "xyz trainer"}
print("my_dictionary = ", my_dictionary, end="\n\n")

# >>> my_dictionary.keys()
# dict_keys(['course', 'mode', 'trainer'])

# if "mode" in my_dictionary:
# OR
if "mode" in my_dictionary.keys():
    print("Key 'mode' is in dictionary'")

# >>> my_dictionary.values()
# dict_values(['python', 'online', 'xyz trainer'])
if "python" in my_dictionary.values():
    print("Value 'python' is in dictionary'")

# >>> my_dictionary.items()
# [ ('course', 'python'), ('mode', 'online'), ('trainer', 'xyz trainer') ]
if ('mode', 'online') in my_dictionary.items():
    print("Both key and value found")

print("#"*40, end="\n\n")
################################
