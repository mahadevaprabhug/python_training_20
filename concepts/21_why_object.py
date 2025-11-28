"""
Why object?
OR
Why it is constructing the object in memory location before storing any values/functions/classes
in memory location?

Why object?
Answer: Idea of object is to provide Encapsulation and Abstraction

In this section, We learn.
1. Encapsulation: Keeping DATA and METHODS together
2. Abstraction:
    - Why they are adding methods in each class?
        -- Idea is, if we implement all the methods
            which is required for that class then
            END-USER will use those methods WITHOUT
            KNOWING IMPLEMENTATION of each method.
"""

print("Methods present in 'str' class")
print("-"*20)
# ----------------

print(dir(str))

print("#"*40, end="\n\n")
################################

print("Create object_1 in memory location and store values")
print("-"*20)
# ----------------

object_1 = "Hi"

print("#"*40, end="\n\n")
################################

print("Create object_2 in memory location and store values")
print("-"*20)
# ----------------

object_2 = "Hello"

print("#"*40, end="\n\n")
################################

print("print DATA present inside object_1")
print("-"*20)
# ----------------

print(object_1)

print("#"*40, end="\n\n")
################################

print("print DATA present inside object_2")
print("-"*20)
# ----------------

print(object_2)

print("#"*40, end="\n\n")
################################

print("print METHODS present inside object_1")
print("-"*20)
# ----------------

print(dir(object_1))

print("#"*40, end="\n\n")
################################

print("print METHODS present inside object_2")
print("-"*20)
# ----------------

print(dir(object_2))

print("#"*40, end="\n\n")
################################
