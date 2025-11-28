"""
Functions with variable arguments
1. Functions with variable POSITIONAL arguments
2. Functions with variable KEYWORD arguments
"""

print("1. Functions with variable POSITIONAL arguments")
print("-"*20)
# ----------------

def add_function(*a):
    print("Received all values and keeping all values in tuple: ", a)


add_function()
add_function(10)
add_function(20, 30, 40, 50)

print("#"*40, end="\n\n")
################################

print("2. Functions with variable KEYWORD arguments")
print("-"*20)
# ----------------

def employee_profile(**a):
    print("Received all argument name, values and keeping all argument name & values in dictionary: ", a)

employee_profile()
employee_profile(name="emp-1", company="XYZ Company")
employee_profile(name="emp-2", company="XYZ Company", email="emp-2@someemail.com")

print("#"*40, end="\n\n")
################################
