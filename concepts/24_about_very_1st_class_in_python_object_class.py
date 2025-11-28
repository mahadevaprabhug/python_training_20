"""
'object' class
- 'object' class is very 1st class in python
- 'object' class is builtin class
- 'object' class is having basic methods which is required for each and every class
    Example:
        - Constructing the object method (method name is __new__)
        - Initializing the object method (method name is __init__)
    like this, some common methods are implemented in 'object' class
- When we create new class, automatically whatever there in 'object' class
    will come our class. This called INHERITANCE
- Not only our class, any class if we take, we can see those methods
    which is coming from 'object' class
"""

print("Inside 'object' class")
print("-"*20)
# ----------------

print(dir(object))

print("#"*40, end="\n\n")
################################

# ----------------
# COMMENT
# ----------------
# So, in previous program, even though class is empty,
#   we can see some methods when we did dir(), so
#   internally those methods are coming from 'object-class'
################################

# ----------------
# We can write class in 2 ways: BOTH are same
# ----------------
# 1-way:
class Employee: # Default inherited from 'object' class only
    # even though we didnt mentioned 'object' class name
    pass
# 2-way
class Employee(object): # Explicitly we mentioned object class name.
    pass
################################
