"""
How to create objects.
    - Answer: Using class, we can create n number of objects in memory location
In this program, we are writing our own class then we are creating objects using our own class
"""
print("Writing our own class")
print("-"*20)
# ----------------

class Employee:
    pass

print("#"*40, end="\n\n")
################################

# ----------------
# About 'pass' keyword
# ----------------
# - 'pass' keyword is dummy keyword, it will not execute anything
# - Use 'pass' keyword to keep any block empty. like if-block, for-block etc
################################

# ----------------
# About 'Employee' class
# ----------------
# - 'Employee' class is EMPTY class
# - 'Employee' class is valid class
# - Using 'Employee' class, we can create n number objects
# - We can store DATA inside each object, and we can access that DATA
# - Since it is EMPTY class, NO functionalities.
# - So, we can make use of this EMPTY class to
#       1. create objects
#       2. store data inside objects
#       3. access data from objects
################################

print("Creating 2 objects")
print("-"*20)
# ----------------

e1 = Employee()
e2 = Employee()

print("#"*40, end="\n\n")
################################

# ----------------
# Total we have 3 objects
# ----------------
# CLASS OBJECT:
#       - In the name of class 'Employee', one object is automatically getting created
#       - Inside this class object 'Employee', all the methods will be stored
#       - We can also make use this class object 'Employee'
#           to keep DATA which is common for all instance object.
# INSTANCE OBJECTS: Which we are creating, that is, e1 & e2
################################