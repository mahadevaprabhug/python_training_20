"""
Strings:
        --  We have option to store name, email-id, word, sentence, paragraph etc
        -- Automatically index number will be assigned to every character
"""

print("Strings PART-1")
print("How to store values")
print("-"*20)
# ----------------

a = 'PERSON'
b = "PERSON'S"
c = """PERSON'S HEIGHT IS XYZ" (" represent inches)"""
d = '''PERSON'S HEIGHT IS XYZ" (" represent inches)'''
e = 'PERSON\'S'

print(a, b, c, d, e, sep='\n')

print("#"*40, end="\n\n")
################################

# ----------------
# About 'print' function
##############
# 1) print(a, b, c, d, e, sep='\n')
#   - Default sep is ONE SPACE, which means, while printing put ONE-SPACE
#       between each value
#   - sep="\n": means, while printing put ONE-\n
#       between each value
#
# 2) print("#"*40, end="\n\n")
#   - default end="\n": Every print is putting one \n at the end
#   - end="\n\n" : put 2 newline at the end
#
# 3) file argumen: we can also pass one more argument to
#       print-function, i.e 'file'. Here we can write to file
#       this we will discuss durin g reading/writing to file
################################

print("Strings PART-2")
print("How to store values")
print("-"*20)
# ----------------

my_file_path_1 = "C:\newfolder\test.py"
# Inside strings
# we are using few characters with \ for some other purpose
# like \n is to put new line, \t is to put tab-space
print("my_file_path_1=", my_file_path_1, sep="\n", end="\n\n")

my_file_path_2 = r"C:\newfolder\test.py"
# r -> raw string, which means, no special meaning for characters with \
print("my_file_path_2 in raw format=", my_file_path_2, sep="\n", end="\n\n")

my_file_path_3 = repr(my_file_path_1)
print("converting my_file_path_1 to raw format=", my_file_path_3, sep="\n", end="\n\n")

print("#"*40, end="\n\n")
################################

print("Strings PART-3")
print("How to store values")
print("-"*20)
# ----------------

x = 10
y = 20
my_string = f"Value os x is {x} and value of y is {y}"
# f - > format
# f -> take care of replacing {variable_name} with value
print("my_string:", my_string)

print("#"*40, end="\n\n")
################################

print("Strings PART-4")
print("Indexes: Each character will be having index number")
print("Using index number, we can do 4 things")
print("1st thing we can do with index number is: We can access individual character by index")
print("-"*20)
# ----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

print("Access character at 0th index using positive index number:", my_string[0])
print("Access character at 0th index using negative index number:", my_string[-8])

# print("Access character at 100th index using positive index number:", my_string[100]) # ERROR

print("#"*40, end="\n\n")
################################

print("Strings PART-5")
print("Indexes: Each character will be having index number")
print("Using index number, we can do 4 things")
print("2nd thing we can do with index number is: We can get substring")
print("-"*20)
# ----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer examples in 6_strings.xlsx
print("substring from index-1 to 6 using positive index number:", my_string[1:6])
print("substring from index-1 to 6 using negative index number:", my_string[-7:-2], end="\n\n")
# In slicing, i.e, while getting substring,
# - character present in start_index i.e, 1 in this example will be included in substring
# - character present in end_index i.e, 6 in this example will be excluded in substring

print("substring from index-1 to END using positive index number:", my_string[1:])
print("substring from index-1 to END using negative index number:", my_string[-7:], end="\n\n")

print("substring from BEGINNING to 6 using positive index number:", my_string[:6])
print("substring from BEGINNING to 6 using negative index number:", my_string[:-2], end="\n\n")


print("#"*40, end="\n\n")
################################

print("Strings PART-6")
print("Indexes: Each character will be having index number")
print("Using index number, we can do 4 things")
print("3rd thing we can do with index number is: We can skip characters in between")
print("-"*20)
# ----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer examples in 6_strings.xlsx
print("substring from index-1 to 6 using positive index number, default step value = 1:", my_string[1:6])
print("substring from index-1 to 6 using negative index number, default step value = 1:", my_string[-7:-2], end="\n\n")
# step value=1: which means, from index-1 to index-6, give me every character
# where character at start_index will be included in the substring
# and character at end_index will be excluded in the substring

print("substring from index-1 to 6 using positive index number, step value = 1:", my_string[1:6:1])
print("substring from index-1 to 6 using negative index number, step value = 1:", my_string[-7:-2:1], end="\n\n")
# step value=1: which means, from index-1 to index-6, give me every character
# where character at start_index will be included in the substring
# and character at end_index will be excluded in the substring

print("substring from index-1 to 6 using positive index number, step value = 2:", my_string[1:6:2])
print("substring from index-1 to 6 using negative index number, step value = 2:", my_string[-7:-2:2], end="\n\n")
# step value=2: which means, from index-1 to index-6, give me every 2nd character
# where character at start_index will be included in the substring
# and character at end_index will be excluded in the substring

print("substring from index-1 to 6 using positive index number, step value = 3:", my_string[1:6:3])
print("substring from index-1 to 6 using negative index number, step value = 3:", my_string[-7:-2:3], end="\n\n")
# step value=3: which means, from index-1 to index-6, give me every 3rd character
# where character at start_index will be included in the substring
# and character at end_index will be excluded in the substring

print("#"*40, end="\n\n")
################################


print("Strings PART-7")
print("Indexes: Each character will be having index number")
print("Using index number, we can do 4 things")
print("4th thing we can do with index number is: We can traverse in reverse order")
print("-"*20)
# ----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer examples in 6_strings.xlsx

# Example to understand reverse-order
# Example: index-6 to 1 in reverse direction
# Mandatory Steps:
# Step-1: Specify stat index = 6
# Step-2: Specify end index = 1
# Step-3: Specify step value = -1
# IMPORTANT: if we miss one step also we will get EMPTY string.

print("substring from index-6 to 1 using positive index number with step value = -1:", my_string[6:1:-1])
print("substring from index-6 to 1 using negative index number with step value = -1:", my_string[-2:-7:-1], end="\n\n")
# step value=-1: which means, from index-6 to index-1, give me every character in reverse direction
# where character at start_index(6) will be included in the substring
# and character at end_index(1) will be excluded in the substring


print("substring from index-6 to 1 using positive index number with step value = -2:", my_string[6:1:-2])
print("substring from index-6 to 1 using negative index number with step value = -2:", my_string[-2:-7:-2], end="\n\n")
# step value=-2: which means, from index-6 to index-1, give me every 2nd character in reverse direction
# where character at start_index(6) will be included in the substring
# and character at end_index(1) will be excluded in the substring

print("#"*40, end="\n\n")
################################

print("Strings PART-8")
print("Methods present inside 'str' class")
print("-"*20)
# ----------------

print(dir(str))

print("#"*40, end="\n\n")
################################

print("Strings PART-9")
print("cubicle_a/object_a in memory location")
print("-"*20)
# ----------------

cubicle_a = "Hi"

print("#"*40, end="\n\n")
################################

print("Strings PART-10")
print("cubicle_b/object_b in memory location")
print("-"*20)
# ----------------

cubicle_b = "Hello"

print("#"*40, end="\n\n")
################################

print("Strings PART-11")
print("DATA present in cubicle_a")
print("-"*20)
# ----------------

print(cubicle_a)

print("#"*40, end="\n\n")
################################

print("Strings PART-12")
print("METHODS present in cubicle_a")
print("-"*20)
# ----------------

print(dir(cubicle_a))

print("#"*40, end="\n\n")
################################

print("Strings PART-13")
print("DATA present in cubicle_b")
print("-"*20)
# ----------------

print(cubicle_b)

print("#"*40, end="\n\n")
################################

print("Strings PART-14")
print("METHODS present in cubicle_b")
print("-"*20)
# ----------------

print(dir(cubicle_b))

print("#"*40, end="\n\n")
################################

# >>> # Example:
# ----------------
# >>> a = 10 # int data
# >>> a
# 10
# >>> id(a)
# 140723751921048
#
# >>> a = "Hello"
# >>> # str data
# >>> # It will create new object and store the values
# >>> # previous object which is having value 10, will go for garbage collection
# >>> id(a)
# 2825336152320
# >>>
################################

print("Strings PART-15")
print("Trying capitalize() method")
print("-"*20)
# ----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

capitalized_string = my_string.capitalize()
print("capitalized_string:", capitalized_string, end="\n\n")

print("#"*40, end="\n\n")
################################

