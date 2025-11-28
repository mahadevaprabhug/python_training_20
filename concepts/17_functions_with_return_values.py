"""
2 cases
case-1: How to access values outside the function
    - CALLED, functions with return values

case-2: How to pass values to variables present inside the function
    - CALLED, functions with arguments

In this program, we are discussing case-1

case-1: How to access values outside the function
    - CALLED, functions with return values
"""

# ----------------
# Steps to be followed to return values from the function
# ----------------
# Step-1: use 'return-statement' inside function to specify values to send outside
# Step-2: While calling the function, assign function-call to some variable so that
#           return value will be stored on that variable
################################

print("Function with SINGLE return value")
print("-"*20)
# ----------------

def employee():
    print("This is inside employee function")
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company)
    # Step-1: use 'return-statement' inside function to specify values to send outside
    return name


# Step-2: While calling the function, assign function-call to some variable so that
#           return value will be stored on that variable
received_value = employee()
print("\nThis is outside employee function, while calling the function")
print("received_value:", received_value)

print("#"*40, end="\n\n")
################################

print("Function with MULTIPLE return values: TUPLE")
print("-"*20)
# ----------------

def employee():
    print("This is inside employee function")
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company)
    # Step-1: use 'return-statement' inside function to specify values to send outside
    return (name, company)


# Step-2: While calling the function, assign function-call to some variable so that
#           return value will be stored on that variable
received_value = employee()
print("\nThis is outside employee function, while calling the function")
print("received_value:", received_value)

print("#"*40, end="\n\n")
################################

print("Function with MULTIPLE return values: LIST")
print("-"*20)
# ----------------

def employee():
    print("This is inside employee function")
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company)
    # Step-1: use 'return-statement' inside function to specify values to send outside
    return [name, company]


# Step-2: While calling the function, assign function-call to some variable so that
#           return value will be stored on that variable
received_value = employee()
print("\nThis is outside employee function, while calling the function")
print("received_value:", received_value)

print("#"*40, end="\n\n")
################################

print("Function with MULTIPLE return values: DICTIONARY")
print("-"*20)
# ----------------

def employee():
    print("This is inside employee function")
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company)
    # Step-1: use 'return-statement' inside function to specify values to send outside
    return {"name": name, "company": company}


# Step-2: While calling the function, assign function-call to some variable so that
#           return value will be stored on that variable
received_value = employee()
print("\nThis is outside employee function, while calling the function")
print("received_value:", received_value)

print("#"*40, end="\n\n")
################################
