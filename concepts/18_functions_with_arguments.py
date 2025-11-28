"""
In program, we will discuss,

case-2: How to pass values to variables present inside the function
    - CALLED, functions with arguments

3 ways to pass values to variables present inside the function

1 way to pass values to variables present inside the function is,
while calling the function, to pass values, we specify only values OR we can specify argument name and values both
    - CALLED, functions with POSITIONAL or KEYWORD arguments

2 way to pass values to variables present inside the function is,
while calling the function, to pass values, we CAN RESTRICT TO specify only values
    - CALLED, functions with ONLY POSITIONAL arguments

3 way to pass values to variables present inside the function is,
while calling the function, to pass values, we CAN RESTRICT TO specify argument name and values both
    - CALLED, functions with ONLY KEYWORD arguments
"""
print("""
1 way to pass values to variables present inside the function is,
while calling the function, to pass values, we specify only values OR we can specify argument name and values both
    - CALLED, functions with POSITIONAL or KEYWORD arguments
""")
print("-"*20)
# ----------------

# name, company are called POSITIONAL or KEYWORD arguments
def employee(name, company):
    my_dictionary = {"name": name, "company": company}
    return my_dictionary

# OPTION-1: We can call this function, and we can specify only values to arguments
received_value = employee("emp-1", "comp-1")
print("received_value:", received_value)

# OPTION-2: We can call this function, and we can specify both argument name and values
received_value = employee(name="emp-1", company="comp-1")
print("received_value:", received_value)

print("#"*40, end="\n\n")
################################

print("""
2 way to pass values to variables present inside the function is,
while calling the function, to pass values, we CAN RESTRICT TO specify only values
    - CALLED, functions with ONLY POSITIONAL arguments
""")
print("-"*20)
# ----------------

# / -> is just a syntax to tell it is only positional arguments
# / -> is not counted as an argument, so we are not passing any values
#       to /
# / -> Below function will be having only 2 arguments i.e, name and company
#       NOT 3 arguments

# name, company are called ONLY POSITIONAL arguments
def employee(name, company, /):
    my_dictionary = {"name": name, "company": company}
    return my_dictionary

# OPTION-1: We can call this function, and we can specify only values to arguments
received_value = employee("emp-1", "comp-1")
print("received_value:", received_value)

# OPTION-2 WILL NOT WORK HERE

# OPTION-2: We can call this function, and we can specify both argument name and values
# received_value = employee(name="emp-1", company="comp-1")
# print("received_value:", received_value)

print("#"*40, end="\n\n")
################################

print("""
3 way to pass values to variables present inside the function is,
while calling the function, to pass values, we CAN RESTRICT TO specify argument name and values both
    - CALLED, functions with ONLY KEYWORD arguments
""")
print("-"*20)
# ----------------

# * -> is just a syntax to tell it is only keyword arguments
# * -> is not counted as an argument, so we are not passing any values
#       to *
# * -> Below function will be having only 2 arguments i.e, name and company
#       NOT 3 arguments

# name, company are called ONLY KEYWORD arguments
def employee(*, name, company):
    my_dictionary = {"name": name, "company": company}
    return my_dictionary

# OPTION-1 WILL NOT WORK HERE

# OPTION-1: We can call this function, and we can specify only values to arguments
# received_value = employee("emp-1", "comp-1")
# print("received_value:", received_value)

# OPTION-2: We can call this function, and we can specify both argument name and values
received_value = employee(name="emp-1", company="comp-1")
print("received_value:", received_value)

print("#"*40, end="\n\n")
################################
