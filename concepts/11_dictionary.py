"""
Dictionary:
        -- We have option to store multiple values like list of employee names
        -- We can KEEP DUPLICATE values
        -- MANUALLY we need to provide index to each value called KEY/VALUE pair
"""

print("Dictionary PART - 1")
print("-"*20)
# ----------------

# key : value format
my_dictionary_1 = {0:5, 1:"python", 2:"online"}
print("my_dictionary_1:", my_dictionary_1, end="\n\n")

# FOR KEYS: we can int, float, string and tuple
# FOR VALUES: In dictionary, we can store any type of values
my_dictionary_2 = {
    "duration": 5,
    "course": "Python",
    "mode": ["online", "offline"],
    "trainer": {"fname": "abc", "lname": "xyz"}
}
print("my_dictionary_2:", my_dictionary_2, end="\n\n")

print("#"*40, end="\n\n")
################################

print("Dictionary PART - 2")
print("Access individual values")
print("-"*20)
# ----------------

my_dictionary = {
    "duration": 5,
    "course": "Python",
    "mode": ["online", "offline"],
    "trainer": {"fname": "abc", "lname": "xyz"}
}
print("my_dictionary:", my_dictionary, end="\n\n")

print("Duration:", my_dictionary["duration"], end="\n\n")
print("Course:", my_dictionary["course"], end="\n\n")
print("Mode:", my_dictionary["mode"], end="\n\n")
print("Trainer:", my_dictionary["trainer"], end="\n\n")
print("Trainer:", my_dictionary["trainer"]["fname"][1], end="\n\n")

print("#"*40, end="\n\n")
################################


print("Dictionary PART - 3")
print("List of methods present in 'dict' class")
print("-"*20)
# ----------------

print(dir(dict))
# OR
print(dir(my_dictionary))

print("#"*40, end="\n\n")
################################

print("Dictionary PART - 4")
print("ADD/REMOVE/UPDATE")
print("-"*20)
# ----------------

my_dictionary = {
    "duration": 5,
    "course": "Python",
}
print("my_dictionary:", my_dictionary, end="\n\n")

# Add/Update:
#   - If key present then UPDATE else ADD new key/value pair
my_dictionary["mode"] = "offline"
# Here, key 'mode' is not present so add new key/value
print("my_dictionary after adding new key 'mode':", my_dictionary, end="\n\n")

my_dictionary["duration"] = 50
# Here, key 'duration' is present so UPDATE
print("my_dictionary after updating key 'duration':", my_dictionary, end="\n\n")

# Remove
my_dictionary.pop("course")
print("my_dictionary after removing key 'course':", my_dictionary, end="\n\n")

print("#"*40, end="\n\n")
################################
